def inc(x):
    return x + 2


def dec(x):
    return x - 2


def test_2_inc():
    assert inc(200) == 202


def test_2_dec():
    assert dec(200) == 198
