class PathFinder:
    def __init__(self, solver):
        self.solver = solver

    def find_path(self, graph, start_node, end_node):
        return self.solver.solve(graph, start_node, end_node)

    def change_solver(self, new_solver):
        self.solver = new_solver