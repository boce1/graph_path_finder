from abc import ABC, abstractmethod

class BaseSolver(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def solve(self, graph, start_node, end_node):
        pass