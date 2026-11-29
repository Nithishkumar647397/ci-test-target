from app import add, is_even


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_is_even_true():
    assert is_even(4) is True
    assert is_even(0) is True


def test_is_even_false():
    assert is_even(3) is False
    assert is_even(-5) is False
