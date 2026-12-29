"""Clause-to-clause reachability and endpoint enumeration via Boolean vectors."""
from itertools import product


def views():
    fam = [{0:1,1:0,2:0},{0:0,1:1,3:0},{2:1,4:0}]
    def code(s):
        return sum(1<<v for v in s)
    def block(v,k):
        return 0 if k<2 and v<2 else v
    def sweep(values,free,ignored):
        sats = {i:{x for x in e if values[x]!=e[x]}
                for i,e in enumerate(fam) if i!=ignored}
        tryset = set()
        execute = set()
        for v in free:
            if all(any(block(v,i)!=block(y,i) for y in z)
                   for i,z in sats.items() if v in z):
                tryset.add(v)
        events = set()
        for v in tryset:
            forbidden = False
            for i,z in sats.items():
                if v in z and not any(block(v,i)!=block(y,i) for y in z-tryset):
                    events.add((i,block(v,i)))
                    forbidden = True
            if not forbidden:
                execute.add(v)
        if any(z and z<=execute for z in sats.values()):
            raise ArithmeticError("failed conservation")
        return tryset,execute,len(events)
    ans=[[0]*8 for i in range(3)]
    words=list(product((0,1),repeat=5))
    for y in words:
        for available in words:
            free=[i for i,v in enumerate(available) if v]
            p,x,howmany=sweep(y,free,None)
            for j,q in enumerate(fam):
                p2,x2,_=sweep(y,free,j)
                if (p-p2)&q.keys() or (x-x2)&q.keys():
                    raise ArithmeticError("flip lost")
                if any((i in x)!=(i in x2) for i in q if y[i]==q[i]):
                    raise ArithmeticError("failed-bit effect")
                part=[1,code(p),code(x),code(x2),code(p2),code(p-x),
                      code((x^x2)&q.keys()),howmany]
                ans[j]=[a+b for a,b in zip(ans[j],part)]
    return ans


def geometry():
    table = [[0]*7 for j in range(4)]
    for a,b,c in product(range(1,16), repeat=3):
        n = (a|b|c).bit_count()
        # In the second clause prior vertices are in a single block as
        # they all lie in the first. In the third only the intersection
        # between the first two clauses determines the block count.
        repeated = int(bool(a&b))
        if a&b:
            repeated += int(bool((a|b)&c))
        else:
            repeated += int(bool(a&c))+int(bool(b&c))
        if repeated>2:
            raise ArithmeticError("bad number of blocks")
        surplus = a.bit_count()+b.bit_count()+c.bit_count()-n
        biggest = 1
        joined = 0
        for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
            pieces = (x&(y|z),) if y&z else (x&y,x&z)
            for p in pieces:
                count = p.bit_count()
                biggest = max(biggest,count)
                joined += max(0,count-1)
        data = (1,n,repeated,repeated**2,joined,surplus,int(surplus>2))
        table[biggest-1]=[v+t for v,t in zip(table[biggest-1],data)]
    return table


def derive():
    return views()+geometry()


def broken():
    return sum(x[-1] for x in geometry())


def accept(got, expected):
    for row,want in zip(got,expected,strict=True):
        if any(a!=b for a,b in zip(row,want,strict=True)):
            raise ValueError("block mismatch")

