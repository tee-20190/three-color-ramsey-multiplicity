"""Quadratic tensor-product Bernstein proof from grid samples."""
from fractions import Fraction as F
from itertools import product

def boxes(heat, heights, tail, cg, cq, fees, cuts):
    s0, s1 = F(77,100), F(856,1000)
    mesh = list(product(range(3),repeat=3))
    count = 0
    for panel, cut in enumerate(cuts):
        freq = [cut.count(k) for k in range(10)]
        wt = [sum(2*j+1 for j,z in enumerate(cut) if z==k) for k in range(10)]
        coeff = sum(w*a for w,(a,b) in zip(wt[1:],heat))/(2*len(cut)**2)
        values = {}
        for key in mesh:
            i,j,k = key
            s = s0+(s1-s0)*i/2
            d = F(j-1,25)
            t = F(896*(2*panel+k),2000*len(cuts))
            x,y = s+d,s-d
            r = x-t
            g = F(51815,100000)+s*F(160544,100000)
            cap = (fees[0]*(2-j)+fees[1]*j)/2
            b = [a*x+h*y+v-g for (a,h),v in zip(heat, heights)]
            credit = t*(t*coeff-sum(f*q for f,q in zip(freq[1:],b))/len(cut))
            bill = (cg+y*cq+cap*t)*t-8*credit
            loss = bill+r*(F(707,1000)*(1+y)+r*tail)-g
            values[key] = [loss]+[loss+r*(a*t-q) for (a,h),q in zip(heat,b)]
        for axis in range(3):
            for key in mesh:
                if key[axis] != 1:
                    continue
                def get(pos):
                    return values[key[:axis]+(pos,)+key[axis+1:]]
                values[key] = [2*b-(a+c)/2 for a,b,c in zip(get(0),get(1),get(2))]
        for row in values.values():
            if max(row) >= 0:
                raise ValueError('red completion on interval '+str(panel))
            count += len(row)
    return count
