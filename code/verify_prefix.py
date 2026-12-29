"""Prefix certificate via concave tangents and Bernstein coefficients."""
from fractions import Fraction as Q
from mathbounds import lo, hi, ep, em, area

L, SF, G = Q(1, 2), Q(856, 1000), Q(211381, 100000)
START, STOP = Q(1, 50), Q(13, 200)
BASE, SLOPE = Q(51815, 100000), Q(160544, 100000)


def rate(x):
    if type(x) is not int or x <= 0 or 2*ep(Q(x, 100000)) >= 1:
        raise ValueError("inadmissible prefix support")
    return Q(x, 100000)


def tangent(h, m):
    def upper(u):
        return -u*lo(1-2*ep(h/u))

    step = m/64
    integral = step*sum(upper(1-j*step) for j in range(1, 64))
    integral += step*(upper(1)+upper(1-m))/2
    slope = upper(1-m)-h
    lower = -(1-m)*hi(1-2*em(h/(1-m)))-h
    # Inflate the intercept by a slope enclosure width for |v-m| <= 1.
    const = integral+h*(L-m)-slope*m+(slope-lower)
    return const, slope


def check(data):
    if type(data) is not dict or set(data) != {"rows", "kappa", "k"}:
        raise ValueError("prefix keys")
    k, q = rate(data["k"]), rate(data["kappa"])
    edge = Q(73, 100)
    if -edge*hi(1-2*em(q/edge)) <= q:
        raise ValueError("prefix endpoint slope")
    ordinary = area(k, k, Q(1), 512)[1]
    end = 2*q*SF+area(q, q, Q(1), 512)[1]
    force, alt = -lo(Q(1, 10)), -lo(Q(9, 20))
    rebate = hi(Q(9, 20))
    if 2*BASE >= force or 2*BASE+SLOPE*Q(79, 100) <= force:
        raise ValueError("prefix stationary point")
    if type(data["rows"]) is not list:
        raise ValueError("prefix row list")
    count, cursor = 3, 0
    for row in data["rows"]:
        if type(row) is not list or len(row) != 3 or any(type(i) is not int for i in row):
            raise ValueError("prefix row format")
        i, j, hv = row
        if not cursor == i < j <= 500 or i < 20 < j or i < 65 < j:
            raise ValueError("prefix coverage")
        cursor = j
        a, b = Q(i, 1000), Q(j, 1000)
        mid = (a+b)/2
        offset, slope = tangent(rate(hv), min(STOP, max(START, mid)))
        inner = START <= a and b <= STOP
        saving = 0
        if inner:
            saving = 2*(1-b)*((Q(3, 4)+a/2)/(25*SF))**2/(L-a)

        def tests(v):
            u = 1-v
            s = Q(3, 4)+v/2
            e = s/SF
            main = offset+slope*v
            yield main+2*k*s*u+ordinary*u*u-saving
            if inner:
                gap = (L-v)/2-e/25
                if gap <= 0 or not Q(77, 100) <= s/u <= SF:
                    raise ValueError("prefix window")
                other = v*force+(L-v)*alt+gap**2*rebate/2
                initial = BASE*u*u+SLOPE*u*s
                final = (u*u-e*e)*force/2
                early = a < Q(35, 1000)
                if not early and s/u < Q(79, 100):
                    raise ValueError("forced slope")
                for paid in (main, other):
                    if early:
                        yield paid+force*u*u/2+(SLOPE*s)**2/(2*force-4*BASE)
                    yield paid+initial
                    yield paid+final+e*e*end
                    yield paid+final+e*e*(BASE+SLOPE*SF)

        for x, y, z in zip(tests(a), tests(mid), tests(b)):
            if max(x, z, 2*y-(x+z)/2) >= G:
                raise ValueError("prefix budget")
            count += 1
    if cursor != 500:
        raise ValueError("prefix incomplete")
    return count
