class Node:
    def __init__(self, value):
        self.value = value
        self.edges: dict["Node", float] = {}

    def add_edge(self, node: "Node", weight: float = 1.0):
        self.edges[node] = weight

    def __lt__(self, other: "Node"):
        return self.value < other.value

    def __gt__(self, other: "Node"):
        return self.value > other.value

    def __repr__(self):
        edges_str = {n.value: w for n, w in self.edges.items()}
        return f"Node({self.value}) -> {edges_str}"