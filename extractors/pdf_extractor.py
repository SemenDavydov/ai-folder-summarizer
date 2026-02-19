from pdf2image import convert_from_path
import pytesseract
from extractors.base import BaseExtractor

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
POPPLER_PATH = r"C:\poppler\Library\bin"


class PDFExtractor(BaseExtractor):

    def extract(self, file_path: str) -> str:
        text = ""
        images = convert_from_path(
            file_path,
            poppler_path=POPPLER_PATH
        )

        for image in images:
            text += pytesseract.image_to_string(image, lang="rus+eng")

        return text
