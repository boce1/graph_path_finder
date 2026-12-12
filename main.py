from service import GraphService
from service import PathRequest
from constants import *

if __name__ == "__main__":
    path_requests = [
        PathRequest(
            file_path="data/image copy.png",
            solver_name=DIJKSTRA_SOLVER,
            start_node="1",
            end_node="6",
            separator=";",
            title="Graph 1"
        ),
        PathRequest(
            file_path="data/image copy.png",
            solver_name=BELLMAN_FORMD_SOLVER,
            start_node="1",
            end_node="6",
            separator=";",
            title="Graph 2"
        )
    ]

    graph_service = GraphService(path_requests)
    graph_service.load()
    graph_service.visualize()