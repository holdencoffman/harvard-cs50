import pytest as pt
import fuel as fl

def test_convert_nonint():
    with pt.raises(ValueError):
        fl.convert('dummystring/5')

def test_convert_zerodenom():
    with pt.raises(ZeroDivisionError):
        fl.convert('5/0')

def test_convert_negfrac():
    with pt.raises(ValueError):
        fl.convert('-5/6')
    with pt.raises(ValueError):
        fl.convert('5/-6')

def test_convert_return():
    assert fl.convert('1/2') == 50

def test_gauge_response():
    assert fl.gauge(1) == 'E'
    assert fl.gauge(50) == '50%'
    assert fl.gauge(99) == 'F'