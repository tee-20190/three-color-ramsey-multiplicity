"""Independent check of the three-colour book. Input integers are scaled by 10^10."""
from fractions import Fraction as R
from active_recount import active
from maths_recount import area, ep, em, hi, lo


def scaled(value):
    return R(value, 10**10)


def prices(p, z, y, red, green, other):
    if not 0 < z < 1 or not 0 < y < 1 or min(red, green, other) <= 0:
        raise ArithmeticError("invalid price or tilt")
    edge = p + z*(1-p)
    divergence = edge*hi(edge/p) + (1-edge)*hi(1-z)
    if red + lo(p)*8 + lo(1-y) <= (y/z)*(1-z):
        raise ArithmeticError("red comparison")
    left = lo(y) + (1-z)*(1-y) - hi(ep(green)+ep(other))
    if left <= 8*divergence:
        raise ArithmeticError("inactive comparison")


def check(data):
    sizes = R(77, 100), R(856, 1000)
    tilts = -R(1, 25), R(1, 25)
    heat = [(*map(scaled, pair), scaled(fee)) for pair, fee in zip(data['heat'], data['area'])]
    c, cg, cq = (scaled(data[name]) for name in ('c', 'cg', 'cq'))
    if [x[0] for x in heat[:4]] != sorted((x[0] for x in heat[:4]), reverse=True):
        raise ArithmeticError("nonmonotone red slopes")
    cap = tuple(map(scaled, data['cap']))
    residue = scaled(data['residue'])
    if min(c, cg, cq, *cap) <= 0:
        raise ArithmeticError("nonpositive book constant")
    if residue < area(R(707, 1000), R(707, 1000), R(1))[1]:
        raise ArithmeticError("residual integral")
    r = R(73, 100)
    for a, b, fee in heat:
        if min(a, b) <= 0 or ep(a) + ep(b) >= 1:
            raise ArithmeticError("heat domain")
        if area(a, b, R(1))[1] > fee:
            raise ArithmeticError("heat integral")
        if -r*hi(1 - em(a/r) - em(b/r)) <= b:
            raise ArithmeticError("heat ordering")
    for column, d in enumerate(tilts):
        p = R(45, 100)+R(322, 1000)*d
        avg = total = 0
        for j, row in enumerate(data['winner'], start=1):
            z, y, cost = map(scaled, (row[0], row[1+column], row[3+column]))
            avg += (heat[(j-1)//48][0]-avg)/j
            prices(p, z, y, 8*avg, cost, 192*c/j)
            total += cost*(2*j-1)
        for s in sizes:
            g = R(51815, 100000)+R(160544, 100000)*s
            debts = [a*(s+d)+b*(s-d)+fee-g for a,b,fee in heat]
            if min(debts) <= 0:
                raise ArithmeticError("nonpositive plane offset")
            if c*(s-d) + total/(2*192**2) + 2*sum(debts[:4]) >= g:
                raise ArithmeticError("winner cap")
        total = 0
        for j, row in enumerate(data['red'], start=1):
            z, y, cost = map(scaled, (row[0], row[1+column], row[3+column]))
            prices(p, z, y, cost, 224*cg/j, 224*cq/j)
            total += cost*(2*j-1)
        if total > cap[column]*(2*224**2):
            raise ArithmeticError("active cap")
    active((sizes, tilts), cap, (cg, cq), heat, residue, data['cuts'])
    return True
