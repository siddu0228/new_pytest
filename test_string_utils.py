# test_string_utils.py
from string_utils import is_palindrome

def test_palindrome_true():
    assert is_palindrome("madam") == True

def test_palindrome_false():
    assert is_palindrome("hello") == False

def test_palindrome_empty():
    assert is_palindrome("") == True
