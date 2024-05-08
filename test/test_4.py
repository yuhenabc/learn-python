def inc(x):
    return x + 1


def dec(x):
    return x - 1


def test_inc():
    print("test_inc")
    assert inc(300) == 301


def test_dec():
    print("test_dec")
    assert dec(300) == 299
