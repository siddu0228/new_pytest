import pytest
from validation import (is_age_valid, is_email_valid, is_name_valid, is_pass_valid)

def test_name_valid():
    assert is_name_valid('sid')
def test_age_valid():
    assert is_age_valid(28)
def test_pass_valid():
    assert is_pass_valid("34235fhdfhgf")
def test_email_valid():
    assert is_email_valid("sidda.kuruva@biogen.com")