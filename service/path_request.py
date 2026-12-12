from dataclasses import dataclass

@dataclass(frozen=True)
class PathRequest:
    file_path: str
    solver_name: str
    start_node: str
    end_node: str
    separator: str | None = ";"
    title: str | None = None