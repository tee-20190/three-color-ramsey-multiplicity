"""Binary arithmetic, endpoint and Bernstein checks."""
from fractions import Fraction as F
import json
from pathlib import Path
import mathbounds as bounds
import verify_prefix
import verify_book

def forbid(value):
    raise ValueError("nonintegral number")

def unique(items):
    if len(items) != len(dict(items)):
        raise ValueError("duplicate JSON key")
    return dict(items)

def read(key):
    return json.loads(Path(key+'.json').read_bytes(), parse_float=forbid,
                      parse_constant=forbid, object_pairs_hook=unique)

def require(okay):
    if not okay:
        raise ValueError("schema or constant check")

def book(data):
    specification = {'heat': (9,2), 'area': (9,), 'cap': (2,), 'red': (224,5),
                     'winner': (192,5), 'cuts': (20,100), 'residue': (), 'c': (),
                     'cg': (), 'cq': ()}
    require(type(data) is dict and set(data)==set(specification))
    def shape(item, sizes, index):
        if not sizes:
            require(type(item) is int)
            if index:
                require(0 <= item <= 9)
        else:
            require(type(item) is list and len(item)==sizes[0])
            for entry in item:
                shape(entry, sizes[1:], index)
    for key,sizes in specification.items():
        shape(data[key], sizes, key=='cuts')
    return verify_book.check(data)

def constants():
    require(F(211381,100000)<bounds.lo(F(207,25)))
    require(bounds.lo(F(8321,1000))>F(211381+497,100000))
    require(2*bounds.ep(F(707,1000))<1)
    require(2**84 * 18 < 8*53*3**53)
    from math import factorial
    require(2**84 < 4**21*factorial(21))
    require(2**84*3**64 < 8**64)
    require(10**23*28 < 27*factorial(27))
    require(10**23 < 10**25)
    require(10*9**32 <= 10**32)
    require(bounds.benchmark())

def run():
    constants()
    p = verify_prefix.check(read('prefix'))
    b = book(read('book'))
    print("primary passed | prefix",p,"| price endpoints 832 | active coefficients",b,
          "| rate brackets 2 | base 207/25")

if __name__ == '__main__':
    run()
