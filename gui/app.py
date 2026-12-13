import os
import tempfile
import uuid
import matplotlib.pyplot as plt
import streamlit as st

from constants import DIJKSTRA_SOLVER, BELLMAN_FORMD_SOLVER
from factory import ReaderFactory
from reader import GraphReader
from service import GraphService, PathRequest

SOLVERS = {
    "Dijkstra's Algorithm": DIJKSTRA_SOLVER,
    "Bellman-Ford Algorithm": BELLMAN_FORMD_SOLVER,
}


@st.cache_data
def extract_nodes(file_bytes: bytes, file_name: str, separator: str) -> tuple[str, list[str]]:
    """Saves the uploaded file once, extracts sorted node IDs for that specific separator, and caches."""
    suffix = os.path.splitext(file_name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(file_bytes)
        tmp_path = tmp.name

    reader = ReaderFactory.create_reader(tmp_path, separator=separator)
    graph = GraphReader(reader).read()
    nodes = sorted(
        [str(node.value) for node in graph],
        key=lambda x: (int(x) if x.isdigit() else float("inf"), x),
    )
    return tmp_path, nodes


def _add_row(default_file: str) -> None:
    st.session_state.request_rows.append(
        {
            "id": str(uuid.uuid4()),
            "file": default_file,
            "separator": ";",
            "solver": "Dijkstra's Algorithm",
            "title": "",
        }
    )


def _remove_row(row_id: str) -> None:
    if len(st.session_state.request_rows) > 1:
        st.session_state.request_rows = [
            r for r in st.session_state.request_rows if r["id"] != row_id
        ]


def render_app() -> None:
    st.set_page_config(page_title="Graph Path Finder", layout="wide")
    st.title("Graph Path Finder")

    # 1. Multi-File Upload & Global Layout Controls
    col1, col2, col3 = st.columns([3, 1, 1])
    uploaded_files = col1.file_uploader(
        "Upload Graph Files (Images or CSVs)",
        type=["png", "jpg", "jpeg", "csv", "txt"],
        accept_multiple_files=True,
    )
    columns_input = col2.number_input("Grid Columns (0 = Auto)", min_value=0, value=0, step=1)
    subplot_w = col3.number_input("Plot Width", min_value=1.0, value=8.0, step=0.5)
    subplot_h = col3.number_input("Plot Height", min_value=1.0, value=8.0, step=0.5)

    if not uploaded_files:
        st.info("Upload one or more files above to configure path requests.")
        st.stop()

    files_by_name = {uf.name: uf for uf in uploaded_files}
    file_names = list(files_by_name.keys())

    # Initialize row list in session_state
    if "request_rows" not in st.session_state or not st.session_state.request_rows:
        st.session_state.request_rows = []
        _add_row(file_names[0])

    # 2. Header & Add Row Button
    header_left, header_right = st.columns([4, 1])
    header_left.subheader("Path Requests")
    header_right.button(
        "➕ Add Path Request",
        on_click=_add_row,
        args=(file_names[0],),
        width="stretch",
    )

    # Column labels
    c_file, c_sep, c_sol, c_start, c_end, c_title, c_del = st.columns(
        [2.2, 0.8, 2.0, 1.1, 1.1, 2.0, 0.5]
    )
    c_file.markdown("**Input File**")
    c_sep.markdown("**Sep**")
    c_sol.markdown("**Solver**")
    c_start.markdown("**Start Node**")
    c_end.markdown("**End Node**")
    c_title.markdown("**Plot Title**")

    # 3. Render Each Request Row Independently
    built_requests: list[PathRequest] = []
    row_errors: list[str] = []

    for idx, row in enumerate(st.session_state.request_rows):
        rid = row["id"]
        c_file, c_sep, c_sol, c_start, c_end, c_title, c_del = st.columns(
            [2.2, 0.8, 2.0, 1.1, 1.1, 2.0, 0.5]
        )

        # Fallback if a previously selected file was removed from uploader
        default_idx = file_names.index(row["file"]) if row["file"] in file_names else 0
        chosen_file = c_file.selectbox(
            "File",
            options=file_names,
            index=default_idx,
            key=f"file_{rid}",
            label_visibility="collapsed",
        )
        row["file"] = chosen_file

        sep_val = (
            c_sep.text_input(
                "Sep",
                value=row["separator"],
                key=f"sep_{rid}",
                label_visibility="collapsed",
            ).strip()
            or ";"
        )
        row["separator"] = sep_val

        solver_label = c_sol.selectbox(
            "Solver",
            options=list(SOLVERS.keys()),
            key=f"solver_{rid}",
            label_visibility="collapsed",
        )

        # Extract valid nodes specifically for THIS row's (file, separator)
        uf = files_by_name[chosen_file]
        try:
            tmp_path, valid_nodes = extract_nodes(uf.getvalue(), uf.name, sep_val)
        except Exception as exc:
            valid_nodes = []
            tmp_path = ""
            row_errors.append(f"Row {idx + 1} ({chosen_file}): Failed to parse graph ({exc}).")

        if valid_nodes:
            start_n = c_start.selectbox(
                "Start",
                options=valid_nodes,
                index=0,
                key=f"start_{rid}_{chosen_file}_{sep_val}",
                label_visibility="collapsed",
            )
            end_n = c_end.selectbox(
                "End",
                options=valid_nodes,
                index=len(valid_nodes) - 1,
                key=f"end_{rid}_{chosen_file}_{sep_val}",
                label_visibility="collapsed",
            )
        else:
            c_start.selectbox("Start", options=["—"], disabled=True, key=f"start_empty_{rid}", label_visibility="collapsed")
            c_end.selectbox("End", options=["—"], disabled=True, key=f"end_empty_{rid}", label_visibility="collapsed")
            start_n, end_n = "", ""

        title_input = c_title.text_input(
            "Title",
            placeholder=solver_label,
            key=f"title_{rid}",
            label_visibility="collapsed",
        )

        c_del.button(
            "✕",
            key=f"del_{rid}",
            on_click=_remove_row,
            args=(rid,),
            disabled=len(st.session_state.request_rows) <= 1,
        )

        if valid_nodes and start_n and end_n:
            built_requests.append(
                PathRequest(
                    file_path=tmp_path,
                    solver_name=SOLVERS[solver_label],
                    start_node=start_n,
                    end_node=end_n,
                    separator=sep_val,
                    title=title_input.strip() or solver_label,
                )
            )

    # 4. Run Visualizer
    if st.button("▶ Start Visualizer", type="primary"):
        if row_errors:
            for err in row_errors:
                st.error(err)
            return

        if not built_requests:
            st.warning("No valid path requests to visualize.")
            return

        cols = int(columns_input) if columns_input > 0 else None

        plt.close("all")
        service = GraphService(
            built_requests,
            columns=cols,
            subplot_size=(float(subplot_w), float(subplot_h)),
        )
        service.load()
        st.caption(f"Loaded {len(service.items)} graph(s) from {len(built_requests)} request(s).")
        service.visualize()

        for num in plt.get_fignums():
            fig = plt.figure(num)
            if fig.get_axes():
                st.pyplot(fig, width="content")
            plt.close(fig)


if __name__ == "__main__":
    render_app()