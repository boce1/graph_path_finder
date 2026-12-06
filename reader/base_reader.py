from abc import ABC, abstractmethod
from pathlib import Path
from graph import Node


class BaseReader(ABC):
    def __init__(self, file_path, separator=";"):
        path = Path(file_path)
        if path.is_absolute():
            self.file_path = path
        else:
            base_dir = Path(__file__).resolve().parent.parent
            self.file_path = (base_dir / path).resolve()

        self.separator = separator
        self.nodes = []

    def get_or_create_node(self, value):
        for node in self.nodes:
            if node.value == value:
                return node
        new_node = Node(value)
        self.nodes.append(new_node)
        return new_node

    @abstractmethod
    def read(self):
        pass

    def is_directed(self) -> bool:
        for node in self.nodes:
            for neighbor, weight in node.edges.items():
                if neighbor == node:
                    continue
                # Asymmetric edge or unequal reverse weight -> directed graph
                if node not in neighbor.edges or neighbor.edges[node] != weight:
                    return True
        return False