from .base_solver import BaseSolver
import heapq

class DijkstraSolver(BaseSolver):
    def solve(self, graph, start_node_name, end_node_name):
        start_node = None
        end_node = None
        for node in graph:
            if node.value == start_node_name:
                start_node = node
            if node.value == end_node_name:
                end_node = node

        if start_node is None or end_node is None:
            raise ValueError("Start or end node not found in the graph.")

        priority_q = []

        distances = {node: float('inf') for node in graph}
        previous_nodes = {node: None for node in graph}

        distances[start_node] = 0
        heapq.heappush(priority_q, (0, start_node))

        while priority_q:
            current_distance, current_node = heapq.heappop(priority_q)

            if current_distance > distances[current_node]:
                continue

            for neighbor, weight in current_node.edges.items():
                distance = current_distance + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous_nodes[neighbor] = current_node
                    heapq.heappush(priority_q, (distance, neighbor))

        if distances[end_node] == float('inf'):
            raise ValueError("No path found from start node to end node.")

        current_node = end_node
        path = []
        while current_node is not None:
            path.append(current_node)
            current_node = previous_nodes[current_node]
        path.reverse()
        
        return path