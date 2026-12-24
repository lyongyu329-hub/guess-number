from guess import check_guess


def test_guess_too_big():
    assert check_guess(60, 50) == "大了"


def test_guess_too_small():
    assert check_guess(40, 50) == "小了"


def test_guess_correct():
    assert check_guess(50, 50) == "对了"


def test_boundaries():
    assert check_guess(100, 100) == "对了"
    assert check_guess(1, 100) == "小了"
    assert check_guess(100, 1) == "大了"