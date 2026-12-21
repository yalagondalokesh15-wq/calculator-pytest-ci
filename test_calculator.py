import pytest
from calculator import BodmasCalculator

@pytest.fixture
def calc():
    return BodmasCalculator()

def test_add(calc):
    assert calc.add(2, 3) == 5

def test_subtract(calc):
    assert calc.subtract(10, 4) == 6

def test_multiply(calc):
    assert calc.multiply(3, 5) == 15

def test_divide(calc):
    assert calc.divide(8, 2) == 4

def test_divide_by_zero(calc):
    with pytest.raises(ValueError):
        calc.divide(10, 0)

def test_invalid_operator(calc):
    with pytest.raises(ValueError):
        calc.calculate(10, 2, '%')

def test_bodmas(calc):
    assert calc.bodmas_simple(2, 3, 4) == 14