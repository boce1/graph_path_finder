from constants import DIJKSTRA_SOLVER
from factory.reader_factory import ReaderFactory
from factory.solver_factory import SolverFactory
from reader.graph_reader import GraphReader
from solver import DijkstraSolver
from graph import Node
from reader import CSVReader
from solver import PathFinder

if __name__ == "__main__":
    file_path = "data/nodes.csv"
    
    reader = ReaderFactory.create_reader(file_path, separator=";")
    graph_reader = GraphReader(reader)
    graph = graph_reader.read()
    print(graph)

    solver = SolverFactory.create_solver(DIJKSTRA_SOLVER)

    path_finder = PathFinder(solver)
    start_node = '1'
    end_node = '4'
    path = path_finder.find_path(graph, start_node, end_node)

    for node in path:
        print(node.value)