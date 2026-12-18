import re
from typing import Dict, List

# Basic starter parser: detects a line containing a product description followed by a price.
# Receipt formats vary, so always review OCR output and parsed rows before saving.
PRICE_LINE = re.compile(r"^(.*?)\s+\$?\s*(\d+\.\d{2})\s*$")
DATE_PATTERN = re.compile(
    r"\bDate\s*:\s*([A-Za-z]{3,9}\s+\d{1,2})",
    re.IGNORECASE
)
STORE_PATTERN = re.compile(
    r"^(?:Store|Merchant|Retailer)\s*:\s*(.+)$|^([A-Z][A-Z ]{2,})$",
    re.IGNORECASE | re.MULTILINE
)
STORE_NUMBER_PATTERN = re.compile(
    r"\bStore\s*#\s*(\d+)\b",
    re.IGNORECASE
)

def parse_receipt_text(text: str) -> List[Dict]:
    items = []
    date_match = DATE_PATTERN.search(text)
    purchase_date = date_match.group(1) if date_match else None
    store_match = STORE_PATTERN.search(text)

store_name = None
if store_match:
    store_name = (store_match.group(1) or store_match.group(2)).strip()

store_number_match = STORE_NUMBER_PATTERN.search(text)
store_number = store_number_match.group(1) if store_number_match else None

if store_name and store_number:
    store = f"{store_name} - Store #{store_number}"
elif store_name:
    store = store_name
else:
    store = None
    for line in text.splitlines():
        match = PRICE_LINE.match(line.strip())
        if match:
            product = match.group(1).strip(" -:")
            if product:
                items.append({
                    "product": product,
                    "price": float(match.group(2)),
                    "currency": "USD",
                    "store": store,
                    "purchase_date": purchase_date,
                })
    return items
