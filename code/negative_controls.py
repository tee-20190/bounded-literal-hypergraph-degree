"""Separated integrity controls vs. mathematical countertests for the manuscript.

Strictly scoped to the blocks suite (excludes transfer/star/packet/DP/spectrum).
Uses zero `assert` statements so behavior is identical under `-B -S` and `-B -S -O`.
"""
import block_a
import block_b
import block_verify


def run_ledger_pinning_controls():
    """Verify exact witness pinning via entrywise mutations of the 52 block ledger entries.

    NOTE: These test integrity of the pinned integer ledger; they are not theorem counterexamples.
    """
    rejected = 0
    for route in (block_a, block_b):
        exact = route.derive()
        route.accept(block_verify.DATA, exact)
        for i, row in enumerate(block_verify.DATA):
            for j in range(len(row)):
                bad = [r[:] for r in block_verify.DATA]
                bad[i][j] += 1
                try:
                    route.accept(bad, exact)
                except ValueError:
                    rejected += 1
                else:
                    raise RuntimeError("Missed block ledger corruption")
    if rejected != 104:
        raise RuntimeError(f"Expected 104 block ledger rejections, got {rejected}")
    return "  [Ledger Pinning] Block controls PASS. 52 changed ledger entries, 104 independent route rejections."


def run_mathematical_countertests():
    """Test genuine mathematical failure modes without reading any pinned ledger."""
    # 1. Replacing repeated blocks by ordinary repeated incidences violates the forest bound
    # on 1,913 of 3,375 three-clause incidence systems (verified independently by both routes).
    ba = block_a.broken()
    bb = block_b.broken()
    if ba != 1913 or bb != 1913:
        raise RuntimeError(f"Expected 1913 ordinary-repeat counterexamples, got {ba}, {bb}")

    # 2. Explicit 2-variable, 1-clause counterexample showing dropping the hard-round veto breaks
    # a satisfied clause: E = {0, 1} forbidding (0, 0) with singleton blocks {0}, {1}, starting at (1, 1)
    # where both variables are offered (B_0 = B_1 = 0). Without veto both flip -> (0, 0) violated;
    # with block-aware veto both are vetoed -> (1, 1) preserved.
    state = {0: 1, 1: 1}
    forb = {0: 0, 1: 0}
    proposers = {0, 1}  # Both have B_v = 0 since the other block satisfies E
    # Without veto:
    no_veto_next = {v: state[v] ^ (1 if v in proposers else 0) for v in state}
    if any(no_veto_next[v] != forb[v] for v in forb):
        raise RuntimeError("No-veto counterexample failed to break clause")
    # With block-aware veto:
    vetoed = {
        v for v in proposers
        if all(u in proposers for u in forb if u != v and state[u] != forb[u])
    }
    veto_next = {v: state[v] ^ (1 if (v in proposers and v not in vetoed) else 0) for v in state}
    if not any(veto_next[v] != forb[v] for v in forb):
        raise RuntimeError("Block-aware veto failed to preserve 2-variable clause")

    return (
        f"  [Math Countertests] Ordinary repeats vs. repeated blocks: {ba}/3375 systems (x2 routes) "
        "refute replacing repeated blocks by ordinary repeats.\n"
        "  [Math Countertests] 2-variable 1-clause hard-round control: no-veto breaks clause ((1,1)->(0,0)); "
        "block-aware veto preserves ((1,1)->(1,1))."
    )


def run():
    return run_ledger_pinning_controls() + "\n" + run_mathematical_countertests()


if __name__ == "__main__":
    print(run())
