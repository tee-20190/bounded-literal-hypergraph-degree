"""Set-based enumeration of proposals, deleted clauses and exterior paths."""
from itertools import product


def moves():
    # The first two clauses share a two-position block.
    family = [
        ((3,4), (7,1)),
        ((3,8), (11,2)),
        ((4,16), (20,4))
    ]
    # The first field of each tuple lists the blocks, the next gives the
    # support and prescribed pattern.
    def step(bits, offer, omit):
        e = [(B,(bits^d)&s) for i,(B,(s,d)) in enumerate(family) if i!=omit]
        trial = offer
        for B,a in e:
            for g in B:
                if a & ~g == 0:
                    trial &= ~a
        flags = []
        veto = 0
        for B,a in e:
            for g in B:
                removed = (g & a & trial) if a & ~g & ~trial == 0 else 0
                flags.append(removed)
                veto |= removed
        done = trial & ~veto
        if done | veto != trial:
            raise ArithmeticError("proposal recovery")
        if any(a and a & ~done == 0 for _,a in e):
            raise ArithmeticError("preservation")
        return done, trial, flags
    rows = [[0]*8 for i in range(3)]
    for bits in range(32):
        for offer in range(32):
            done, trial, flags = step(bits,offer,-1)
            for i,(_, (s,d)) in enumerate(family):
                altered, prop, _ = step(bits,offer,i)
                failed = s & ~(bits^d)
                if done&s&~altered or trial&s&~prop or failed & (done^altered):
                    raise ArithmeticError("deletion monotonicity")
                row = rows[i]
                for j,v in enumerate((1,trial,done,altered,prop,trial^done,
                                      (done^altered)&s, sum(a>0 for a in flags))):
                    row[j]+=v
    return rows


def geometry(broken):
    choices = [{x for x in range(4) if mask>>x&1} for mask in range(1,16)]
    rows = [[0]*7 for i in range(4)]
    for clauses in product(choices,repeat=3):
        seen = set()
        rep = 0
        largest = 0
        join = 0
        retained = []
        for i,c in enumerate(clauses):
            left = set(c)
            saved = set()
            while left:
                u = min(left)
                z = {u}
                while True:
                    old = len(z)
                    for j,q in enumerate(clauses):
                        if i!=j and q&z:
                            z |= q
                    if len(z)==old:
                        break
                block = c&z
                left -= block
                largest = max(largest,len(block))
                join += len(block)-1
                repeats = block&seen
                if repeats:
                    rep += 1
                    saved.add(min(repeats))
                saved |= block-seen
            seen |= c
            retained.append(saved)
        if rep>=3:
            raise ArithmeticError("spanner surplus")
        # Cycle detector for retaining all incidences, the faulty rule.
        size = sum(map(len,clauses))-len(seen)
        if broken:
            if size>=3:
                rows[0][0]+=1
        else:
            row = rows[largest-1]
            for j,v in enumerate((1,len(seen),rep,rep*rep,join,size,size>=3)):
                row[j]+=v
    return rows


def broken():
    return geometry(True)[0][0]


def derive():
    return moves()+geometry(False)


def accept(got, expected):
    if got!=expected:
        raise ValueError("wrong block ledger")

