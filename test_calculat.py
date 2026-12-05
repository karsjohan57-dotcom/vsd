import pytest

from calculat import square

def test_positive():
    assert square(2) == 4
    assert square(3) == 9

def test_zero():
    assert square(0) == 0

def test_negative():
    assert square(-3) == 9

def test_decimal():
    assert square(1.5) == 2.25

def test_str():
    with pytest.raises(TypeError):
        square("cat")