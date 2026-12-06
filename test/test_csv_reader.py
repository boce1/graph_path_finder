from reader import CSVReader
from factory import ReaderFactory
from reader import GraphReader

if __name__ == "__main__":
    file_path = "data/nodes.csv"

    reader = ReaderFactory.create_reader(file_path, separator=";")
    graph_reader = GraphReader(reader)
    # reader = CSVReader(file_path, separator=";")
    graph = graph_reader.read()
    print(graph)

