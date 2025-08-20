from Example2 import reverse_string
import pytest


# Test for standard string reverse

def test_standard_string_reverse():
    assert reverse_string("Hello") == "olleH"
    assert reverse_string("How are you?") == "?uoy era woH"

# Test for pre reversed string

def test_pre_reversed_string():
    assert reverse_string("doog") == "good"
    assert reverse_string("?uoy dna") == "and you?"

def test_string_empty():
    assert reverse_string("") == ""




