"""Fresh, shape-preserving corrupted inputs. No manifest gates in these calls."""
import copy
import verify
import verify_prefix
import checks_recount
import prefix_recount

def must_fail(check, data, label):
    try:
        check(data)
    except (ValueError, ArithmeticError):
        return
    raise RuntimeError("accepted corruption: "+label)

def change(original, path, new):
    obj = copy.deepcopy(original)
    ptr = obj
    for key in path[:-1]:
        ptr = ptr[key]
    ptr[path[-1]] = new
    return obj

def cases(b):
    unit = 10**10
    yield 'ordinary suffix support', ['k'], 85000
    yield 'forced suffix support', ['kappa'], 73000
    yield 'terminal slope', ['kappa'], 85000
    yield 'prefix window support', ['rows',5,2], 90000
    yield 'late ordinary support', ['rows',10,2], 90000
    yield 'green active tilt', ['winner',7,1], 99*unit//100
    yield 'green alternative price', ['winner',191,4], unit//2
    yield 'green total only', ['winner',190,3], 20*unit
    yield 'green opponent bill', ['c'], unit
    yield 'red active price', ['red',220,3], 2*unit
    yield 'red alternative price', ['cq'], unit//5
    yield 'red moment witness', ['red',180,2], unit//100
    yield 'red total only', ['red',192,4], 20*unit
    yield 'residual red integral', ['residue'], 7*unit//10
    yield 'heat integral', ['area',5], 4*unit//10
    yield 'heat intercept expense', ['area',2], 6*unit//10
    yield 'nonmonotone slope', ['heat',1,0], 12*unit//10
    yield 'heat order at small mass', ['heat',8,1], 6*unit//10
    yield 'red cap lower', ['cap',0], 4*unit
    yield 'red polynomial only', ['cap',1], 5*unit
    yield 'red opponent expense', ['cg'], 2*unit
    yield 'no credit on one panel', ['cuts',14], [0]*100
    yield 'late support used early', ['cuts',13], [9]*100
    yield 'swapped support timing', ['cuts',15], b['cuts'][15][::-1]

def run():
    b,p = verify.read('book'),verify.read('prefix')
    total = 0
    for name,path,value in cases(b):
        if path[0] in b:
            original, a, r = b,verify.book,checks_recount.inspect_book
        else:
            original, a, r = p,verify_prefix.check,prefix_recount.check
        bad = change(original,path,value)
        if bad == original:
            raise RuntimeError("unchanged input")
        must_fail(a,copy.deepcopy(bad),name)
        must_fail(r,bad,name)
        print("rejected by both |",name)
        total += 1
    print("controls passed |",total,"mutations |",2*total,"rejections")

if __name__ == '__main__':
    run()
