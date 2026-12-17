from receipt_parser import parse_receipt_text

def test_parse_product_price_line():
    result = parse_receipt_text("Large Eggs       6.47\\n")
    assert len(result) == 1
    assert result[0]["product"] == "Large Eggs"
    assert result[0]["price"] == 6.47
