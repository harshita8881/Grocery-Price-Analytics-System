from PIL import Image
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
def extract_text(image_path: str) -> str:
    """Extract text from a receipt image using the local Tesseract installation."""
    return pytesseract.image_to_string(Image.open(image_path))
