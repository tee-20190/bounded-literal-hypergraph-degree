"""Finite stress tests for block-based decisions and repeated-block bounds.
Rows 1-3 enumerate 32 initial assignments x 32 offer masks on three
binary clauses, once for each possible deletion. The columns give count,
sums of masks of tentative and executed moves, deleted outcomes in the
opposite order, veto and on-clause change masks, and veto flag count.
All gates are open before the hard rule.
Rows 4-7 enumerate 15^3 ordered incidence systems with three labelled
nonempty clauses on four possible positions. The rows group by maximum
block size. Columns count systems, then sum union size, repeated blocks,
their squares, merged pairs counted as block size minus one, ordinary
repeat counts and ordinary repeat counts exceeding the forest bound.
The wrong rule retains every repeated incidence and asserts at most two
ordinary repeats in this three-clause model.
"""
import block_a
import block_b


DATA=[
    [1024,11776,9152,10304,12416,2624,1152,512],
    [1024,11776,9152,10880,12672,2624,1728,512],
    [1024,11776,9152,12992,14336,2624,3840,512],
    [1336,4588,2108,3772,0,2108,0],
    [1200,4332,2274,4422,2628,3588,1074],
    [688,2604,1364,2716,3012,2940,688],
    [151,604,302,604,987,836,151]
]


def run():
    for route in (block_a,block_b):
        route.accept(DATA,route.derive())
    return "Blocks PASS x2. 3072 deletion tests, 3375 incidence systems."


def negative():
    n=0
    for route in (block_a,block_b):
        exact=route.derive()
        route.accept(DATA,exact)
        for i,row in enumerate(DATA):
            for j in range(len(row)):
                bad=[z[:] for z in DATA]
                bad[i][j]+=1
                try:
                    route.accept(bad,exact)
                except ValueError:
                    n+=1
                else:
                    raise ArithmeticError("block ledger corruption")
        if route.broken()!=1913:
            raise ArithmeticError("broken ordinary repeat model")
    if n!=104:
        raise ArithmeticError("wrong block count")
    return ("Block controls PASS. 52 changed ledger entries, 104 route rejections. "
            "1913 systems refute replacing repeated blocks by ordinary repeats.")


if __name__=="__main__":
    print(run())
    print(negative())

