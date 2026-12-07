from plates import is_valid

def test_duoletter_start():
    assert is_valid('123') == False

def test_char_length():
    assert is_valid('a') == False
    assert is_valid('adfghjk') == False

def test_numbers_at_end():
    assert is_valid('ad12fg') == False

def test_first_num():
    assert is_valid('aded01') == False

def test_per_ws_punc():
    assert is_valid('ad.') == False
    assert is_valid('ad d') == False
    assert is_valid('aa!d') == False

def test_valid_plate():
    assert is_valid('HJ1998') == True