from .base_solver import BaseSolver

from .base_solver import BaseSolver

class BellmanFordSolver(BaseSolver):
    def solve(self, graph, start_node_name, end_node_name):
        if self.are_weights_negative(graph):
            raise ValueError("Graph contains negative weights, Bellman-Ford algorithm cannot be applied.")

        start_node, end_node = self.find_start_and_end_nodes(graph, start_node_name, end_node_name)

        distances = {node: float('inf') for node in graph}
        previous_nodes = {node: None for node in graph}
        distances[start_node] = 0

        # collect all directed edges as (u, v, weight)
        edges = [
            (node, neighbor, weight)
            for node in graph
            for neighbor, weight in node.edges.items()
        ]

        # relax all edges |V| - 1 times
        for _ in range(len(graph) - 1):
            updated = False
            for u, v, weight in edges:
                if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                    distances[v] = distances[u] + weight
                    previous_nodes[v] = u
                    updated = True
            
            # early exit if no distances changed in this pass
            if not updated:
                break

        if distances[end_node] == float('inf'):
            raise ValueError("No path found from start node to end node.")

        current_node = end_node
        path = []
        while current_node is not None:
            path.append(current_node)
            current_node = previous_nodes[current_node]
        path.reverse()

        return path