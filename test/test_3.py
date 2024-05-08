def inc(x):
    return x + 3


def dec(x):
    return x - 3


def test_3_inc():
    assert inc(300) == 303


def test_3_dec():
    assert dec(300) == 297
