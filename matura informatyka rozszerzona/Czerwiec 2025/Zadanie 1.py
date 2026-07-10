def skróć(x):
    if int(x) < 10:
        return 0
    else:
        str_ = str(x)
        return int(str_[0:len(str_)-1])


def dopisz(x):
    return int(str(x) + "0")


def ostatnia(x):
    return int(str(x)[-1])


def f(a, b):

    if b == 0:
        return 0
    k = ostatnia(b)
    w = f(a, skróć(b))
    w = dopisz(w)
    while k > 0:
        w = w + a
        k = k - 1
    return w