from solver.dijkstra import DijkstraSolver
from constants import DIJKSTRA_SOLVER

class SolverFactory:
    @staticmethod
    def create_solver(solver_type):
        if solver_type == DIJKSTRA_SOLVER:
            return DijkstraSolver()
