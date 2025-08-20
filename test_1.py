from Example1 import is_even

# Test cases for is_even function
# Positive even numbers


def test_even_numbers():
    assert is_even(2) == True
    assert is_even(10) == True


# Positive odd numbers


def test_odd_numbers():
    assert is_even(3) == False
    assert is_even(17) == False

# Zero special case even number


def test_zero_number():
    assert is_even(0) == True

# Negative numbers


def test_negative_numbers():
    assert is_even(-2)==True
    assert is_even(-7)==False


print("All test cases passed")
