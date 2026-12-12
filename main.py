from service import GraphService
from service import PathRequest
from constants import *

if __name__ == "__main__":
    path_requests = [
        PathRequest(
            file_path="data/image.png",
            solver_name=DIJKSTRA_SOLVER,
            start_node="1",
            end_node="6",
            separator=";",
            title="Dijstra's Algorithm"
        ),
        PathRequest(
            file_path="data/image.png",
            solver_name=BELLMAN_FORMD_SOLVER,
            start_node="1",
            end_node="6",
            separator=";",
            title="Bellman-Ford Algorithm"
        )
    ]

    graph_service = GraphService(path_requests)
    graph_service.load()
    graph_service.visualize()