import os
from extractors.pdf_extractor import PDFExtractor
from extractors.image_extractor import ImageExtractor


def get_extractor(file_path: str):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return PDFExtractor()
    elif ext in [".jpg", ".png", ".jpeg"]:
        return ImageExtractor()

    return None