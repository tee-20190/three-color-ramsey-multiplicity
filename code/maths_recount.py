"""Independent decimal enclosures via square roots and positive series."""
from functools import cache
from fractions import Fraction
from math import isqrt

D = 10**23


def _unit(n, d):
    root = (n*D)//d
    for _ in range(5):
        root = isqrt(root*D)
    p = (root-D)*D//root
    term, total = D, 0
    for i in range(1, 25):
        term = term*p//D
        total += term//i
    return 32*total


TEN = _unit(10, 1)


def _ln(x, y, up):
    if x <= 0 or y <= 0:
        raise ArithmeticError("log outside domain")
    if x < y:
        return -_ln(y, x, not up)
    decades = 0
    while x >= 10*y:
        y *= 10
        decades += 1
    val = TEN*decades + _unit(x, y)
    return val + (4096*(decades+1) if up else 0)


@cache
def lo(x):
    return Fraction(_ln(x.numerator, x.denominator, False), D)


@cache
def hi(x):
    return Fraction(_ln(x.numerator, x.denominator, True), D)


def _exp(n, d, up):
    if n < 0 or d <= 0:
        raise ArithmeticError("exp domain")
    if not n:
        return D
    if n >= 64*d:
        return int(up)
    summand = partial = D
    for index in range(1, 27):
        summand = (summand*n)//(index*64*d)
        partial += summand
    if up:
        result = (D*D+partial-1)//partial
        for _ in range(6):
            result = (result*result+D-1)//D
        return result
    result = (D*D)//(partial+96)
    for _ in range(6):
        result = result*result//D
    return result


@cache
def ep(x):
    return Fraction(_exp(x.numerator, x.denominator, True), D)


@cache
def em(x):
    return Fraction(_exp(x.numerator, x.denominator, False), D)


@cache
def area(a, b, u, n=1024):
    if type(n) != int or n <= 0 or u < 0:
        raise ArithmeticError("invalid panel count or endpoint")
    rates = (a,) if b is None else (a,b)
    if min(rates) <= 0:
        raise ArithmeticError("nonpositive rate")
    if u == 0:
        return Fraction(0), Fraction(0)
    top = n**3
    rates = [(x.numerator*u.denominator*top, x.denominator*u.numerator) for x in rates]

    def point(index, denom, upper):
        remain = D - sum(_exp(denom*j, k*index, upper) for j, k in rates)
        return index*_ln(D, remain, upper)

    edges = [top-j**3 for j in range(n+1)]
    lower = sum((p-q)*point(p+q, 2, False) for p,q in zip(edges, edges[1:]))
    upper = (edges[0]-edges[1])*point(top, 1, True)
    for i in range(1,n):
        upper += (edges[i-1]-edges[i+1])*point(edges[i], 1, True)
    unit = Fraction(u*u, 2*D*top*top)
    return lower*unit, upper*unit


def benchmark():
    for r, h, lower, upper in ((3,761700,832100,832200), (2,357773,218058,218059)):
        def estimate(j):
            x = Fraction(h + j*800, 1000000)
            return tuple(y+(r-1)*x for y in area(x, None if r==2 else x, Fraction(1)))

        mid, right, left = map(estimate, (0, 1, -1))
        if not (left[0] > mid[1] < right[0] and mid[1] < lo(Fraction(upper,100000))):
            raise ArithmeticError("invalid convex bracket")
        for bound in (left, right):
            if bound[1] + hi(Fraction(lower,100000)) >= mid[0]*2:
                raise ArithmeticError("insufficient lower bound")
    return True
