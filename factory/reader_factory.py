from reader.csv_reader import CSVReader

class ReaderFactory:
    @staticmethod
    def create_reader(file_path: str, separator: str | None = None):
        if file_path.lower().endswith(".csv"):
            return CSVReader(file_path, separator or ",")

        raise ValueError(f"Unsupported file format: {file_path}")