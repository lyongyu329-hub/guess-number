import pytest

from guess import check_guess


@pytest.mark.parametrize(
    "guess, answer, expected",
    [
        (60, 50, "大了"),
        (40, 50, "小了"),
        (50, 50, "对了"),
        (100, 100, "对了"),
        (1, 100, "小了"),
        (100, 1, "大了"),
        (51, 50, "大了"),
        (49, 50, "小了"),
    ],
)
def test_check_guess(guess, answer, expected):
    assert check_guess(guess, answer) == expected