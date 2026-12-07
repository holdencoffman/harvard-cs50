from twttr import shorten

def test_vowel_removal():
    assert shorten('aeiou') == ''

def test_lowercase():
    assert shorten('lrdfgha') == 'lrdfgh'

def test_upperercase():
    assert shorten('lrdfghA') == 'lrdfgh'

def test_numbers():
    assert shorten('123dfg') == '123dfg'

def test_punctuation():
    assert shorten('123ds!') == '123ds!'