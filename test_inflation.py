from inflation import price_change_percent

def test_price_increase():
    assert price_change_percent(2.0, 3.0) == 50.0

def test_price_decrease():
    assert price_change_percent(4.0, 3.0) == -25.0

def test_zero_start_price():
    assert price_change_percent(0.0, 3.0) is None
