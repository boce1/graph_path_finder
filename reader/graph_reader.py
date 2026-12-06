class GraphReader:
    def __init__(self, reader):
        self.reader = reader

    def read(self):
        return self.reader.read()

    def change_reader(self, new_reader):
        self.reader = new_reader

    def is_directed(self):
        return self.reader.is_directed()