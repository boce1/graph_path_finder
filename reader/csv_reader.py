from .base_reader import BaseReader
from graph import Node
import csv

class CSVReader(BaseReader):
    def read(self):
        with open(self.file_path, mode="r", encoding="utf-8", newline="") as file:
            reader = csv.reader(file, delimiter=self.separator)
            header = [col.strip() for col in next(reader)]

            if len(header) != len(set(header)):
                raise ValueError("Duplicate column names found in the header.")

            for row_idx, row in enumerate(reader):
                if not row:
                    continue

                node = self.get_or_create_node(header[row_idx])

                for col_idx, cell in enumerate(row):
                    cell = cell.strip()
                    if not cell:  # skip empty cells (no edge)
                        continue

                    weight = float(cell)
                    if weight < 0:
                        raise ValueError(f"Negative weight found in row {row_idx + 2}, col {col_idx + 1}: {weight}")

                    neighbor_node = self.get_or_create_node(header[col_idx])
                    node.add_edge(neighbor_node, weight)

        return self.nodes
