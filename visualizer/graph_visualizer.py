import matplotlib.pyplot as plt
import networkx as nx
import math
from typing import Sequence
import matplotlib.pyplot as plt
import networkx as nx
from constants import *


class GraphVisualizer:
    def __init__(self, cols: int | None = None, subplot_size: tuple[float, float] = (6.0, 5.0)):
        self.cols = cols
        self.subplot_size = subplot_size

    def visualize(self, items: Sequence[tuple]) -> None:
        if not items:
            return

        total = len(items)
        cols = self.cols or math.ceil(math.sqrt(total))
        rows = math.ceil(total / cols)

        fig, axes = plt.subplots(
            rows,
            cols,
            figsize=(self.subplot_size[0] * cols, self.subplot_size[1] * rows),
            squeeze=False,
        )
        flat_axes = axes.flatten()

        for idx, entry in enumerate(items):
            graph, shortest_path, is_directed = entry[:3]
            title = entry[3] if len(entry) > 3 else f"Graph {idx + 1} ({'Directed' if is_directed else 'Undirected'})"
            self._draw_single(flat_axes[idx], graph, shortest_path, is_directed, title)

        for idx in range(total, len(flat_axes)):
            flat_axes[idx].axis("off")

        plt.tight_layout()
        plt.show()

    def _create_nx_graph(self, graph, is_directed: bool):
        G = nx.DiGraph() if is_directed else nx.Graph()

        for node in graph:
            G.add_node(node.value)
            for neighbor, weight in node.edges.items():
                if node.value == neighbor.value:
                    continue

                if is_directed:
                    G.add_edge(node.value, neighbor.value, weight=weight)
                elif not G.has_edge(node.value, neighbor.value):
                    G.add_edge(node.value, neighbor.value, weight=weight)

        return G

    def _is_highlighted(self, u, v, is_directed: bool, path_edges: set) -> bool:
        if is_directed:
            return (u, v) in path_edges
        return tuple(sorted((u, v), key=str)) in path_edges

    def _draw_single(self, ax, graph, shortest_path, is_directed: bool, title: str) -> None:
        G = self._create_nx_graph(graph, is_directed)

        pos = nx.spring_layout(G, seed=SEED, k=K)
        rad = RAD if is_directed else 0.0

        path_values = [n.value for n in shortest_path] if shortest_path else []
        if is_directed:
            path_edges = set(zip(path_values, path_values[1:]))
        else:
            path_edges = {
                tuple(sorted((u, v), key=str))
                for u, v in zip(path_values, path_values[1:])
            }

        node_colors = [RED if n in path_values else "lightblue" for n in G.nodes()]
        edge_colors = [RED if self._is_highlighted(u, v, is_directed, path_edges) else GRAY for u, v in G.edges()]
        edge_widths = [DIRECTED_WIDTH if self._is_highlighted(u, v, is_directed, path_edges) else UNDIRECTED_WIDTH for u, v in G.edges()]

        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors, node_size=NODE_SIZE)
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=NODE_SIZE // 100, font_weight="bold")

        edge_kwargs = {}
        if is_directed:
            edge_kwargs["arrowsize"] = ARROW_SIZE
            edge_kwargs["connectionstyle"] = f"arc3,rad={rad}"

        nx.draw_networkx_edges(
            G,
            pos,
            ax=ax,
            edge_color=edge_colors,
            width=edge_widths,
            arrows=is_directed,
            **edge_kwargs,
        )

        edge_labels = nx.get_edge_attributes(G, "weight")
        label_kwargs = {}
        if is_directed:
            label_kwargs["connectionstyle"] = f"arc3,rad={rad}"

        nx.draw_networkx_edge_labels(
            G,
            pos,
            ax=ax,
            edge_labels=edge_labels,
            label_pos=0.3 if is_directed else 0.5,
            rotate=False,
            font_size=9,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#cbd5e1", alpha=0.95),
            **label_kwargs,
        )

        ax.set_title(title, fontsize=11, fontweight="bold")
        ax.axis("off")