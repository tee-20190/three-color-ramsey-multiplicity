"""Check price, heat and envelope inequalities at the required corners."""
from fractions import Fraction as F
from mathbounds import lo, hi, em, ep, area
from verify_red import boxes

def need(test, label):
    if not test:
        raise ValueError(label)

def number(x):
    return F(x, 10**10)

def check_fee(p, z, v, a, b, c):
    need(0 < v < 1 and 0 < z < 1 and min(a, b, c) > 0, 'prices/domains')
    need(a > -8*lo(p)-lo(1-v)+v*(1-z)/z, 'active price')
    q = p + (1-p)*z
    divergence = q*hi(q/p)+(1-q)*hi(1-z)
    charge = -lo(v)-(1-z)*(1-v)+8*divergence
    need(-hi(ep(b)+ep(c)) > charge, 'alternative price')

def check(data):
    heat = [tuple(map(number, row)) for row in data['heat']]
    need(all(heat[i][0]>=heat[i+1][0] for i in range(3)), "slope order")
    hh = F(707,1000)
    tail = number(data['residue'])
    need(area(hh, hh, F(1))[1] <= tail, 'residual heat')
    heights = list(map(number, data['area']))
    low = F(73,100)
    for (a,b), h in zip(heat, heights):
        need(min(a,b)>0 and ep(a)+ep(b)<1, 'heat domain')
        need(-low*hi(1-em(a/low)-em(b/low)) > b, 'alternate heat')
        need(area(a,b,F(1))[1] <= h, 'area cap')
    c, cg, cq = map(number, (data['c'],data['cg'],data['cq']))
    fees = list(map(number, data['cap']))
    for side in range(2):
        d = F(2*side-1,25)
        p = F(45,100)+F(322,1000)*d
        totals = []
        for key in ('winner','red'):
            n = len(data[key])
            total = running = 0
            for j,row in enumerate(data[key],1):
                z,v,b = map(number, (row[0],row[1+side],row[3+side]))
                u = F(j,n)
                if key=='winner':
                    running += heat[4*(j-1)//n][0]
                    prices = (8*running/j, b, c/u)
                else:
                    prices = (b, cg/u, cq/u)
                check_fee(p,z,v,*prices)
                total += b*(2*j-1)
            totals.append(total/(2*n*n))
        need(totals[1] <= fees[side], 'red schedule cap')
        for s in (F(77,100),F(856,1000)):
            x,y,g = s+d,s-d,F(51815,100000)+F(160544,100000)*s
            intercepts = [a*x+b*y+h-g for (a,b),h in zip(heat,heights)]
            need(min(intercepts)>0, 'stopping intercept')
            need(c*y+totals[0]+2*sum(intercepts[:4]) < g, 'winner budget')
    return boxes(heat, heights, tail, cg, cq, fees, data['cuts'])
