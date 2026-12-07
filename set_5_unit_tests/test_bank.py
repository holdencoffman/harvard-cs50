from bank import value

def test_value():
    assert value('hello') == 0
    assert value('h') == 20
    assert value('d') == 100

def test_case_sensitivity():
    assert value('HELLO') == 0

def test_entire_phrase():
    assert value('hello, world') == 0