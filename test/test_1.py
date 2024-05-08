def inc(x):
    return x + 1


def dec(x):
    return x - 1


def test_1_inc():
    assert inc(100) == 101


def test_1_dec():
    assert dec(100) == 99
