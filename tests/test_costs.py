from app.costs import late_fee

def test_no_fee():
    assert late_fee(0)==0.0

def test_normal_fee():
    assert late_fee(6)==1.2

def test_borders_fee():
    assert late_fee(1)==0.2
    assert late_fee(24)==4.80

def test_maximum_fee():
    assert late_fee(25)==5.00
    assert late_fee(32)==5.00

