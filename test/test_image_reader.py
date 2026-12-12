from reader import ImageReader
from factory import ReaderFactory
from reader import GraphReader

if __name__ == "__main__":
    file_path = "data/image.png"

    reader = ReaderFactory.create_reader(file_path)
    graph_reader = GraphReader(reader)

    graph = graph_reader.read()
    print(graph)