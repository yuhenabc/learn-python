def inc(x):
    return x + 4


def dec(x):
    return x - 4


def test_4_inc():
    assert inc(400) == 404


def test_4_dec():
    assert dec(400) == 396
