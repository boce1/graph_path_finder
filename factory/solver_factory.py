from solver.dijkstra import DijkstraSolver
from solver.bellman import BellmanFordSolver
from constants import BELLMAN_FORMD_SOLVER, DIJKSTRA_SOLVER

class SolverFactory:
    @staticmethod
    def create_solver(solver_type):
        if solver_type == DIJKSTRA_SOLVER:
            return DijkstraSolver()
        elif solver_type == BELLMAN_FORMD_SOLVER:
            return BellmanFordSolver()
