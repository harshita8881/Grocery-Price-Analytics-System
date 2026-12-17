from PIL import Image
import pytesseract

def extract_text(image_path: str) -> str:
    """Extract text from a receipt image using the local Tesseract installation."""
    return pytesseract.image_to_string(Image.open(image_path))
