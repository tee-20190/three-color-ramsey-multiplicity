"""Polarization of the active-colour stopping polynomial on each prism."""
from fractions import Fraction as R
from itertools import combinations_with_replacement, product


def polarization(segment):
    # For endpoints a,b of a blossom argument the square has value a*b.
    for a, b in combinations_with_replacement(segment, 2):
        mid = (a+b)/2
        yield mid, a*b-mid**2


def active(orders, caps, prices, heat, residue, cuts):
    # heat entry (A,B,I) has b = I - intercept + bs*s + bd*d.
    cg, cq = prices
    planes = [(0, 0, 0, 0)]
    for a, b, fee in heat:
        planes.append((a, fee - R(51815, 100000), a+b-R(160544, 100000), a-b))
    coeff = R(707, 1000)
    width = R(896, 20000)
    for k, row in enumerate(cuts):
        if any(not 0 <= i < len(planes) for i in row):
            raise ArithmeticError("illegal cut plane")
        # H = alpha*T^2 - T*(beta0+beta1*s+beta2*d)
        alpha = sum(planes[i][0]*(2*j+1) for j, i in enumerate(row))*R(1, 20000)
        beta = [sum(planes[i][j] for i in row)*R(1, 100) for j in (1, 2, 3)]
        tbox = width*k, width*(k+1)
        for (s, ds), (d, dd), (t, dt) in product(*map(polarization, (*orders, tbox))):
            y, gap = s-d, s+d-t
            cap = caps[0] + (caps[1]-caps[0])*(25*d+1)/2
            t2 = t*t+dt
            h = alpha*t2 - (beta[0]+s*beta[1]+d*beta[2])*t
            fixed = (cg+cq*y)*t + cap*t2 - 8*h
            fixed += coeff*(gap*(1+y)+ds-dd) + residue*(gap*gap+ds+dd+dt)
            fixed -= R(51815, 100000)+R(160544, 100000)*s
            for i, (a, b0, bs, bd) in enumerate(planes):
                # Polarize (x-T)(A_i*T-b_i), taking each repeated variable separately.
                varying = gap*(a*t-b0-bs*s-bd*d) - a*dt - bs*ds - bd*dd
                if fixed + varying >= 0:
                    raise ArithmeticError("active stop", k, i, s, d, t)
