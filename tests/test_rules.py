from app.rules import is_late


def test_is_late_normal():
    assert is_late(16, 14) is True
    assert is_late(10, 14) is False


def test_is_late_on_border():
    assert is_late(14, 14) is False


def test_is_late_zero_or_negative():
    assert is_late(0, 14) is False
    assert is_late(-1, 14) is False