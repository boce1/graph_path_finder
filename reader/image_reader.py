from .base_reader import BaseReader
from img2table.document import Image
from img2table.ocr import TesseractOCR
import cv2
import pytesseract
import pandas as pd
import numpy as np

class ImageReader(BaseReader):
    def scale_image(self, image, scale_factor):
        img = cv2.imread(image)
        img_up = cv2.resize(img, None, fx=scale_factor, fy=scale_factor, interpolation=cv2.INTER_CUBIC)
        return img_up

    def ocr_header(self, padded_img):
        for psm in (10, 8, 6, 7):
            config = f"--psm {psm} -c tessedit_char_whitelist=0123456789"
            text = pytesseract.image_to_string(padded_img, lang="eng", config=config).strip()
            if text:
                return text
        return ""

    def prepare_cell(self, crop, thin_bold=False):
        gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)

        # Normalize height to ~60px so Tesseract sees consistent font size regardless of input resolution
        h, w = thresh.shape
        if h > 0 and w > 0:
            target_h = 60
            new_w = max(1, int(w * (target_h / h)))
            thresh = cv2.resize(thresh, (new_w, target_h), interpolation=cv2.INTER_AREA)

        # Dilating white (255) shrinks black (0) bold strokes so it doesn't look like a solid blob
        if thin_bold:
            kernel = np.ones((2, 2), np.uint8)
            thresh = cv2.dilate(thresh, kernel, iterations=1)

        return cv2.copyMakeBorder(thresh, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=255)

    def crop_cells(self, scale, table, scaled_img):
        grid = []
        margin = 2 * scale
    
        for row_idx, cells in table.content.items():
            row_data = []
            for col_idx, cell in enumerate(cells):
                if row_idx == 0 and col_idx == 0:
                    row_data.append("")
                    continue
                
                x1 = max(0, int(cell.bbox.x1 * scale + margin))
                y1 = max(0, int(cell.bbox.y1 * scale + margin))
                x2 = min(scaled_img.shape[1], int(cell.bbox.x2 * scale - margin))
                y2 = min(scaled_img.shape[0], int(cell.bbox.y2 * scale - margin))
    
                crop = scaled_img[y1:y2, x1:x2]
                if crop.size == 0:
                    row_data.append("")
                    continue
                
                is_header = (row_idx == 0 or col_idx == 0)
                padded = self.prepare_cell(crop, thin_bold=is_header)

                if is_header:
                    text = self.ocr_header(padded)
                else:
                    config = "--psm 7 -c tessedit_char_whitelist=0123456789,.-"
                    text = pytesseract.image_to_string(padded, lang="eng", config=config).strip()
        
                row_data.append(text.replace("\n", " "))

            grid.append(row_data)
    
        return pd.DataFrame(grid)

    def read(self):
        # ocr = TesseractOCR(n_threads=4, lang="eng", psm=11)
        doc = Image(self.file_path)
        tables = doc.extract_tables(implicit_rows=False, borderless_tables=False) # find grid

        if len(tables) == 0:
            raise ValueError(f"No tables found in the image: {self.file_path}")

        scale_factor = 2
        scaled_img = self.scale_image(self.file_path, scale_factor)  # scale the image by a factor of 2

        df = self.crop_cells(scale_factor, tables[0], scaled_img)

        # extract explicit column labels (row 0, cols 1..) and row labels (rows 1.., col 0)
        col_headers = [str(col).strip() for col in df.iloc[0, 1:]]
        row_headers = [str(row).strip() for row in df.iloc[1:, 0]]

        if len(col_headers) != len(set(col_headers)):
          raise ValueError("Duplicate column names found in the header.")
        if len(row_headers) != len(set(row_headers)):
          raise ValueError("Duplicate row names found in the first column.")

        # cnvert weight matrix to floats
        weights = df.iloc[1:, 1:].replace(",", ".", regex=True)
        weights = weights.apply(pd.to_numeric, errors="coerce")

        # iterate independently over row_headers and col_headers (works for any N x M shape)
        for r_idx, src_name in enumerate(row_headers):
          if not src_name:
            continue
          node = self.get_or_create_node(src_name)

          for c_idx, dst_name in enumerate(col_headers):
            if not dst_name:
              continue

            weight = weights.iat[r_idx, c_idx]
            if pd.isna(weight):  # skip empty cells
              continue

            neighbor_node = self.get_or_create_node(dst_name)
            node.add_edge(neighbor_node, float(weight))

        # ensure any column-only nodes with zero outgoing/incoming edges still exist in self.nodes
        for dst_name in col_headers:
          if dst_name:
            self.get_or_create_node(dst_name)

        for dst_name in row_headers:
            if dst_name:
                self.get_or_create_node(dst_name)

        return self.nodes
