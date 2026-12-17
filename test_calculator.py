import pytest
from calculator import Calculator

@pytest.fixture
def calc():
    return Calculator()

@pytest.mark.parametrize('method,a,b,expected',[
    ('add',2,3,5),('add',-2,2,0),('add',0.1,0.2,0.3),
    ('subtract',8,3,5),('subtract',3,8,-5),
    ('multiply',-3,4,-12),('multiply',7,0,0),
    ('divide',9,3,3),('divide',5,2,2.5),('divide',-6,2,-3),
])
def test_arithmetic(calc,method,a,b,expected):
    assert getattr(calc,method)(a,b)==pytest.approx(expected)

@pytest.mark.parametrize('a',[0,5,-3])
def test_divide_zero(calc,a):
    with pytest.raises(ZeroDivisionError):
        calc.divide(a,0)

@pytest.mark.parametrize('n,expected',[(-1,False),(0,False),(1,False),(2,True),(3,True),(4,False),(17,True),(25,False)])
def test_prime(calc,n,expected):
    assert calc.is_prime_number(n) is expected
