from abc import ABC, abstractmethod

class BaseSolver(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def solve(self, graph, start_node, end_node):
        pass

    def are_weights_negative(self, graph):
        for node in graph:
            for weight in node.edges.values():
                if weight < 0:
                    return True
        return False

    def find_start_and_end_nodes(self, graph, start_node_name, end_node_name):
        start_node = None
        end_node = None
        for node in graph:
            if node.value == start_node_name:
                start_node = node
            if node.value == end_node_name:
                end_node = node

        if start_node is None or end_node is None:
            raise ValueError("Start or end node not found in the graph.")

        return start_node, end_node