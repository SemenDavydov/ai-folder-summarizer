from PIL import Image
import pytesseract
from extractors.base import BaseExtractor

# Явно указываем путь к tesseract.exe
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


class ImageExtractor(BaseExtractor):

    def extract(self, file_path: str) -> str:
        image = Image.open(file_path)
        return pytesseract.image_to_string(image, lang="rus+eng")
