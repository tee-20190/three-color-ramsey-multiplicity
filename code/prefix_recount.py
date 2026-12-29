"""Recount by integrating a secant majorant and maximizing quadratics."""
from fractions import Fraction as F
import maths_recount as r


def positive(row):
    return type(row) is int and row > 0


def support(value):
    if not positive(value):
        raise ValueError("rate format")
    z = F(value, 10**5)
    if z <= r.hi(F(2)):
        raise ValueError("logarithm barrier")
    return z


def ceiling(f0, fc, f1):
    # The quadratic in local coordinates has constant f0 and value fc at 1/2.
    a = 2*(f1+f0-2*fc)
    b = f1-f0-a
    if a < 0 and 0 < b < -2*a:
        return f0-b*b/(4*a)
    return max(f0, f1)


def check(data):
    if not isinstance(data, dict) or sorted(data) != ["k", "kappa", "rows"]:
        raise ValueError("unexpected prefix input")
    rows = data["rows"]
    if not isinstance(rows, list) or not rows:
        raise ValueError("no prefix table")
    k = support(data["k"])
    p = support(data["kappa"])
    if 3*r.em(100*p/73) <= 1:
        raise ValueError("terminal derivative")
    boundary = F(107, 125)
    ordinary = r.area(k, k, F(1), 384)[1]
    tail = r.area(p, p, F(1), 384)[1]+2*p*boundary
    fine = r.hi(F(10))
    coarse = r.hi(F(20, 9))
    back = r.lo(F(20, 9))
    curvature = fine-F(103630, 100000)
    rate_low = F(160544, 100000)*F(77, 100)
    if not 0 < curvature < F(160544, 100000)*F(1535, 1930):
        raise ValueError("slope bound")
    excess = max(curvature-rate_low, F(0))**2/(2*curvature)
    cuts = [0]
    tally = 3
    for spec in rows:
        if type(spec) != list or len(spec) != 3:
            raise ValueError("prefix triple")
        left, right, rate = spec
        if type(left) != int or left != cuts[-1] or not positive(right) or not left < right <= 500:
            raise ValueError("invalid partition")
        cuts.append(right)
        h = support(rate)
        a, b = F(left, 1000), F(right, 1000)
        t = 1-a
        d = b-a
        inside = 20 <= left < right <= 65
        start = r.area(h, h, F(1), 288)[1]-r.area(h, h, t, 288)[0] if left else F(0)

        def price(x):
            return x*r.hi(1/(1-2*r.ep(h/x)))

        y, z = price(t), price(1-b)
        bonus = F(0)
        if inside:
            bonus = (1-b)*((3+2*a)/(50*boundary))**2/(1-2*a)

        def bills(lam):
            v = a+d*lam
            left_mass = F(1, 2)-v
            u = 1-v
            sides = 2-left_mass
            e = sides/(2*boundary)
            primary = h*left_mass+start+d*lam*(y+(z-y)*lam/2)
            results = [primary+u*(ordinary*u+k*sides)-bonus]
            if inside:
                if not 77*u <= 50*sides or e > u or 25*left_mass <= 2*e:
                    raise ValueError("window side condition")
                spare = v*fine+left_mass*coarse-back*(left_mass-2*e/25)**2/8
                interruption = fine*(u-e)*(u+e)/2
                if left < 35:
                    cost = u*(51815*u+80272*sides)/100000+excess
                    results.extend([cost+primary,cost+spare])
                for rem, extra in ((u, 0), (e, interruption)):
                    local = rem*(51815*rem+80272*sides)/100000+extra
                    results.extend([local+spare, local+primary])
                results.extend([e*e*tail+interruption+c for c in (spare, primary)])
            return results

        columns = zip(*(bills(x) for x in (F(0), F(1, 2), F(1))))
        for values in columns:
            if 100000*ceiling(*values) >= 211381:
                raise ValueError("prefix total")
            tally += 1
    if cuts[-1] != 500 or not {20, 65}.issubset(cuts):
        raise ValueError("incomplete cover")
    return tally
