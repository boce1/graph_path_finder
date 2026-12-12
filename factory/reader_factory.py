from reader.csv_reader import CSVReader
from reader.image_reader import ImageReader
from constants import SUPPORTED_IMAGE_FORMATS

class ReaderFactory:
    @staticmethod
    def create_reader(file_path: str, separator: str | None = None):
        file_name = file_path.lower()
        if file_name.endswith(".csv"):
            return CSVReader(file_path, separator or ",")
        elif file_name.endswith(tuple(SUPPORTED_IMAGE_FORMATS)):
            return ImageReader(file_path)

        raise ValueError(f"Unsupported file format: {file_path}")