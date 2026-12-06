from constants import DIJKSTRA_SOLVER
from factory.reader_factory import ReaderFactory
from factory.solver_factory import SolverFactory
from graph import Node
from reader.graph_reader import GraphReader
from reader.graph_reader import GraphReader
from visualizer import GraphVisualizer
from solver import DijkstraSolver, PathFinder
from reader import CSVReader

if __name__ == "__main__":
    cases = [
        ("data/nodes.csv", ";", "1", "4"),
        ("data/nodes2.csv", ";", "1", "5"),
    ]

    solver = SolverFactory.create_solver(DIJKSTRA_SOLVER)
    path_finder = PathFinder(solver)
    seq = []

    for file_path, separator, start_node, end_node in cases:
        reader = ReaderFactory.create_reader(file_path, separator=separator)
        graph_reader = GraphReader(reader)

        graph = graph_reader.read()
        path = path_finder.find_path(graph, start_node, end_node)
        is_directed = graph_reader.is_directed()

        seq.append((graph, path, is_directed))


    visualizer = GraphVisualizer()
    visualizer.visualize(seq)