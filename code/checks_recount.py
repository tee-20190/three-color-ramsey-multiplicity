"""Decimal arithmetic, secant and direct polarized checks."""
from fractions import Fraction as R
from pathlib import Path
import json
from book_recount import check
import maths_recount as numeric
import prefix_recount

def stop(*ignored):
    raise ArithmeticError("unexpected input")

def fields(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            stop()
        result[name] = value
    return result

def load(path):
    with Path(path).open(encoding='utf8') as f:
        return json.load(f, parse_constant=stop, parse_float=stop, object_pairs_hook=fields)

def inspect_book(d):
    keys = 'c cap cg cq residue area heat red winner cuts'.split()
    if type(d) != dict or sorted(d) != sorted(keys):
        stop()
    def ints(vec, size):
        if type(vec)!=list or len(vec)!=size or any(type(i)!=int for i in vec):
            stop()
    ints([d[a] for a in ('c','cg','cq','residue')], 4)
    ints(d['area'], 9)
    ints(d['cap'], 2)
    for label, m, n in (('cuts',20,100),('heat',9,2),('winner',192,5),('red',224,5)):
        if type(d[label]) != list or len(d[label]) != m:
            stop()
        for row in d[label]:
            ints(row,n)
    return check(d)

def numeric_checks():
    if numeric.em(R(211381,100000))*207 <= 25:
        stop()
    if numeric.em(R(211878,100000))*8321 <= 1000:
        stop()
    if R(707,1000) <= numeric.hi(R(2)):
        stop()
    from math import prod
    err = (R(2,53*3**53)*R(9,8), R(1,4**21*prod(range(1,22))),
           R(3,8)**64)
    if max(err)*2**84 >= 1:
        stop()
    tail = R(28,27*prod(range(2,28)))
    if 10**23 * max(tail,R(10,9*25*10**25)) >= 1 or R(10,9)**32 < 10:
        stop()
    numeric.benchmark()

def run():
    numeric_checks()
    total = prefix_recount.check(load('prefix.json'))
    inspect_book(load('book.json'))
    print("recount passed | prefix",total,"| price endpoints 832 | active coefficients 5400",
          "| rate brackets 2 | base 207/25")

if __name__ == '__main__':
    run()
