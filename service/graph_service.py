from constants import *
from factory import *
from graph import *
from reader import *
from solver import *
from visualizer import *
from typing import Sequence
from .path_request import PathRequest

class GraphService:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(
        self,
        path_requests: Sequence[PathRequest] | None = None,
        columns: int | None = None,
        subplot_size: tuple[float, float] = (6.0, 5.0),
    ):
        if not self._initialized:
            self.visualizer = GraphVisualizer(cols=columns, subplot_size=subplot_size)
            self.items: list[tuple] = []
            self.path_requests: list[PathRequest] = []
            self._initialized = True

        # Always update requests & visualizer settings when passed
        if path_requests is not None:
            self.path_requests = list(path_requests)
        self.visualizer = GraphVisualizer(cols=columns, subplot_size=subplot_size)

    def load(self):
        self.items.clear()

        for request in self.path_requests:
            reader = ReaderFactory.create_reader(request.file_path, separator=request.separator)
            graph_reader = GraphReader(reader)

            graph = graph_reader.read()
            is_directed = graph_reader.is_directed()

            solver = SolverFactory.create_solver(request.solver_name)
            path_finder = PathFinder(solver)
            shortest_path = path_finder.find_path(graph, request.start_node, request.end_node)

            self.items.append((graph, shortest_path, is_directed, request.title))

    def visualize(self):
        self.visualizer.visualize(self.items)