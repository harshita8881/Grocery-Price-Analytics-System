import re
from typing import Dict, List

# Basic starter parser: detects a line containing a product description followed by a price.
# Receipt formats vary, so always review OCR output and parsed rows before saving.
PRICE_LINE = re.compile(r"^(.*?)\s+\$?\s*(\d+\.\d{2})\s*$")

def parse_receipt_text(text: str) -> List[Dict]:
    items = []
    for line in text.splitlines():
        match = PRICE_LINE.match(line.strip())
        if match:
            product = match.group(1).strip(" -:")
            if product:
                items.append({
                    "product": product,
                    "price": float(match.group(2)),
                    "currency": "USD",
                    "store": None,
                    "purchase_date": None,
                })
    return items
