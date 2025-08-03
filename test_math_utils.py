import pytest
from math_utils import square

@pytest.mark.parametrize("num, expected", [
    (2, 4),
    (3, 9),
    (-4, 16),
    (0, 0)
])
def test_square(num, expected):
    assert square(num) == expected
