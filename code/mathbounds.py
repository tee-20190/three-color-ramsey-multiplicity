"""Binary fixed-point enclosures. See Part F of the paper for the error bounds."""
from fractions import Fraction as F
from functools import lru_cache

S = 1 << 84


def _series(n, d):
    t = S*(n-d)//(n+d)
    square = (t*t) >> 84
    z, total = t, 0
    for k in range(1, 53, 2):
        total += z//k
        z = (z*square) >> 84
    return 2*total


TWO = _series(2, 1)


@lru_cache(maxsize=16384)
def _log(n, d):
    if min(n, d) <= 0:
        raise ValueError("nonpositive logarithm")
    k = n.bit_length() - d.bit_length()
    n <<= max(-k, 0)
    d <<= max(k, 0)
    if n < d:
        k -= 1
        n *= 2
    v = _series(n, d) + k*TWO
    return v + 192*min(k, 0), v + 192*(1 + max(k, 0))


def lo(x):
    return F(_log(x.numerator, x.denominator)[0], S)


def hi(x):
    return F(_log(x.numerator, x.denominator)[1], S)


@lru_cache(maxsize=65536)
def _neg(n, d):
    if n < 0 or d <= 0:
        raise ValueError("expected nonnegative exponent argument")
    if n == 0:
        return S, S
    if n >= 64*d:
        return 0, 1
    a = b = S
    d <<= 8
    for j in range(20, 0, -1):
        w = j*d
        a, b = S+(-n*b)//w, S-(n*a)//w
    a -= 1
    for _ in range(8):
        a, b = (a*a) >> 84, -((-b*b) >> 84)
    return a, min(b, S)


def em(x):
    return F(_neg(x.numerator, x.denominator)[0], S)


def ep(x):
    return F(_neg(x.numerator, x.denominator)[1], S)


@lru_cache(maxsize=8192)
def area(a, b, u, n=1024):
    if type(n) is not int or n < 1 or u < 0 or a <= 0 or (b is not None and b <= 0):
        raise ValueError("integral domain")
    if not u:
        return F(0), F(0)
    width = 2*n*n
    ratios = [F(h, u)*width for h in (a, b) if h is not None]

    def value(v, upper):
        mass = S
        for h in ratios:
            mass -= _neg(h.numerator, h.denominator*v)[upper]
        return -v*_log(mass, S)[1-upper]

    left = low = high = old = 0
    for i in range(n-1, -1, -1):
        right = width - 2*i*i
        end = value(right, 1)
        low += (right-left)*value((left+right)//2, 0)
        high += (right-left)*(old+end)
        old, left = end, right
    scale = F(u)**2/(S*width**2)
    return low*scale, high*scale/2


def benchmark():
    for b, center, small, big in ((1,357773,218058,218059), (2,761700,832100,832200)):
        low, high = [], []
        for i in (-800, 0, 800):
            h = F(center+i, 10**6)
            x, y = area(h, h if b == 2 else None, F(1))
            low.append(b*h+x)
            high.append(b*h+y)
        if high[1] >= min(low[0], low[2], lo(F(big, 10**5))):
            raise ValueError("benchmark upper or bracket")
        if 2*low[1] - max(high[0], high[2]) <= hi(F(small, 10**5)):
            raise ValueError("benchmark lower")
    return True
