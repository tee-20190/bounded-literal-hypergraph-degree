"""Exact property & analytic stress suite for the manuscript.

Independently checks:
  1. Hard-round veto preservation + flag recovery + no-veto counterexamples (10,000 random rounds).
  2. Multi-round deletion coupling with an allowed intra-block 4-cycle (10,000 runs, 800,000 checks)
     plus own-block disagreement control proving ignoring own-block mates is strictly necessary.
  3. Exact Fraction monotonicity of Q in the rates (2,000 correlated block laws).
  4. Exact Fraction Weighted Local Lemma (Section 2, Lemma 2) across 300 product spaces.
  5. Exact Fraction joint liveness bound (4) across 4,000 word families (r = 2..5, conflicts included).
  6. large-r crossover table (b=2,3; m=10^3, 10^6), parameter exponents, §6 cooling, and §8 tail constants.

Pure Python standard library; zero `assert` statements (identical under -B -S and -B -S -O).
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, exp, log
import random


def _rand_partition(rng, vs, b):
    vs = list(vs)
    rng.shuffle(vs)
    out = []
    while vs:
        k = rng.randrange(1, b + 1)
        out.append(frozenset(vs[:k]))
        vs = vs[k:]
    return out


def _sat_vars(clause, st):
    return [v for v, f in clause[0].items() if st[v] != f]


def _block_of(clause, v):
    for A in clause[1]:
        if v in A:
            return A
    raise RuntimeError(f"Variable {v} missing from block partition")


def _bcount(clauses, v, st):
    cnt = 0
    for E in clauses:
        if v in E[0] and st[v] != E[0][v]:
            A = _block_of(E, v)
            if not any(st[u] != E[0][u] for u in E[0] if u not in A):
                cnt += 1
    return cnt


def _hard_round(clauses, st, want, use_veto=True):
    prop = {v for v in want if _bcount(clauses, v, st) == 0}
    ex = set()
    for v in prop:
        ok = True
        if use_veto:
            for E in clauses:
                if v in E[0] and st[v] != E[0][v]:
                    A = _block_of(E, v)
                    sats = _sat_vars(E, st)
                    outside = [u for u in sats if u not in A]
                    if all(u in prop for u in outside):
                        ok = False
                        break
        if ok:
            ex.add(v)
    nxt = dict(st)
    for v in ex:
        nxt[v] ^= 1
    return prop, ex, nxt


def check_hard_round_veto():
    rng = random.Random(202612281)
    rounds = 0
    broken_with_veto = 0
    flag_failures = 0
    broken_no_veto = 0
    for _ in range(250):
        n = rng.randrange(3, 7)
        clauses = []
        for _ in range(rng.randrange(1, 5)):
            s = rng.randrange(2, n + 1)
            vs = rng.sample(range(n), s)
            clauses.append(({v: rng.randrange(2) for v in vs}, _rand_partition(rng, vs, rng.randrange(1, 4))))
        for _ in range(40):
            st = {v: rng.randrange(2) for v in range(n)}
            want = {v for v in range(n) if rng.random() < 0.75}
            prop, ex, nxt = _hard_round(clauses, st, want, use_veto=True)
            rounds += 1
            for E in clauses:
                if _sat_vars(E, st) and not _sat_vars(E, nxt):
                    broken_with_veto += 1
            # Verify exact recovery of proposal set from executed flips + per-block flags:
            rec = set(ex)
            for E in clauses:
                sats = _sat_vars(E, st)
                for A in {_block_of(E, v) for v in sats}:
                    if all(u in prop for u in sats if u not in A):
                        rec |= {u for u in sats if u in A and u in prop}
            if rec != prop:
                flag_failures += 1
            _, _, no_veto_nxt = _hard_round(clauses, st, want, use_veto=False)
            if any(_sat_vars(E, st) and not _sat_vars(E, no_veto_nxt) for E in clauses):
                broken_no_veto += 1

    if broken_with_veto != 0 or flag_failures != 0 or broken_no_veto < 500:
        raise RuntimeError(
            f"Hard-round check failed: broken={broken_with_veto}, flags={flag_failures}, no_veto={broken_no_veto}"
        )
    return (
        f"  [1. Hard-Round Veto & Flags] PASS. {rounds} arbitrary-partition rounds: "
        f"0 broken clauses, 0 flag-recovery failures; no-veto control breaks {broken_no_veto} rounds."
    )


def _simulate_system(clauses, bits, offer, coin, n_rounds, n_soft, rate, x_sched):
    st = dict(bits)
    hist = [dict(st)]
    for t in range(n_rounds):
        cand = [v for v in st if offer[v] == t]
        if t < n_soft:
            flips = [v for v in cand if coin[v] < rate[v][bits[v]] * (x_sched[t] ** _bcount(clauses, v, st))]
            for v in flips:
                st[v] ^= 1
        else:
            want = {v for v in cand if coin[v] < rate[v][bits[v]]}
            _, _, st = _hard_round(clauses, st, want, use_veto=True)
        hist.append(dict(st))
    return hist


def check_deletion_coupling_with_intrablock_cycle():
    # E0 = {0,1|2|3} and E1 = {0,1|4|5} share the 2-element block {0,1} (an allowed 4-cycle!).
    rng = random.Random(202612282)
    base = [
        ((0, 1, 2, 3), [{0, 1}, {2}, {3}]),
        ((0, 1, 4, 5), [{0, 1}, {4}, {5}]),
        ((2, 6, 7), [{2}, {6}, {7}]),
        ((4, 8, 9), [{4}, {8}, {9}]),
        ((3, 10), [{3}, {10}]),
    ]
    checks = 0
    imp_fail = 0
    ext_disagree = 0
    own_block_disagree = 0
    for _ in range(10000):
        clauses = [
            ({v: rng.randrange(2) for v in vs}, [frozenset(A) for A in bl])
            for vs, bl in base
        ]
        bits = {v: rng.randrange(2) for v in range(11)}
        offer = {v: rng.choice([0, 1, 2, 3, 99]) for v in bits}
        coin = {v: rng.random() for v in bits}
        rate = {v: (rng.random(), rng.random()) for v in bits}
        full = _simulate_system(clauses, bits, offer, coin, 4, 2, rate, [0.6, 0.3])
        for idx, E in enumerate(clauses):
            dele = _simulate_system(clauses[:idx] + clauses[idx + 1:], bits, offer, coin, 4, 2, rate, [0.6, 0.3])
            for t in range(5):
                for v in E[0]:
                    checks += 1
                    if full[t][v] == E[0][v] and dele[t][v] != E[0][v]:
                        imp_fail += 1
                    if bits[v] != E[0][v] and offer[v] >= t:
                        A = _block_of(E, v)
                        for u in E[0]:
                            if u not in A and full[t][u] != dele[t][u]:
                                ext_disagree += 1
                            if u in A and u != v and full[t][u] != dele[t][u]:
                                own_block_disagree += 1

    if imp_fail != 0 or ext_disagree != 0 or own_block_disagree == 0:
        raise RuntimeError(
            f"Deletion coupling failed: imp={imp_fail}, ext={ext_disagree}, own={own_block_disagree}"
        )
    return (
        f"  [2. Deletion Coupling + Intra-Block Cycle] PASS. {checks} checks: "
        f"0 failure-implication errors, 0 exterior-block disagreements; "
        f"{own_block_disagree} own-block disagreements (confirming own-block mates must be ignored)."
    )


def check_q_monotonicity_exact():
    rng = random.Random(202612283)

    def eval_Q(blocks, law, rates):
        prod_fail = F(1)
        for A in blocks:
            tot = F(0)
            for pat, pr in law[A].items():
                term = F(1)
                for i, satbit in enumerate(pat):
                    if satbit:
                        term *= rates[(A, i)]
                tot += pr * term
            prod_fail *= tot
        return F(1) - prod_fail

    trials = 2000
    for _ in range(trials):
        blocks = list(range(rng.randrange(1, 4)))
        law = {}
        a1 = {}
        a2 = {}
        for A in blocks:
            k = rng.randrange(1, 4)
            wts = [rng.randrange(1, 10) for _ in range(1 << k)]
            tot = sum(wts)
            law[A] = {pat: F(w, tot) for pat, w in zip(product((0, 1), repeat=k), wts)}
            for i in range(k):
                r1 = F(rng.randrange(0, 11), 20)
                r2 = r1 + F(rng.randrange(0, 10), 20)
                if r2 > 1:
                    r2 = F(1)
                a1[(A, i)] = r1
                a2[(A, i)] = r2
        if eval_Q(blocks, law, a2) > eval_Q(blocks, law, a1):
            raise RuntimeError("Q monotonicity violation")

    return f"  [3. Exact Q-Monotonicity] PASS. {trials} exact Fraction correlated-block laws (0 violations)."


def check_weighted_lll_exact():
    rng = random.Random(202612284)
    nv = 4
    pts = list(product((0, 1), repeat=nv))
    passed = 0
    attempts = 0
    while passed < 300 and attempts < 20000:
        attempts += 1
        terms = []
        for _ in range(rng.randrange(2, 5)):
            sup = tuple(sorted(rng.sample(range(nv), rng.randrange(1, 3))))
            grp = rng.randrange(3)
            tab = {
                k: F(rng.choice([0, 0, 0, 1, 2, 5]), rng.choice([4, 8, 16, 32]))
                for k in product((0, 1), repeat=len(sup))
            }
            terms.append((sup, grp, tab))
        xs = [2 * sum(t[2].values()) / len(t[2]) for t in terms]
        if any(x > F(1, 2) for x in xs):
            continue
        # (log 2)/2 = 0.34657359...; test conservative rational threshold 3465/10000 < (log 2)/2.
        if any(
            sum(
                xs[j] for j in range(len(terms))
                if terms[j][1] == terms[i][1] or (set(terms[j][0]) & set(terms[i][0]))
            ) > F(3465, 10000)
            for i in range(len(terms))
        ):
            continue

        def Z(subset):
            tot = F(0)
            grps = {terms[i][1] for i in subset}
            for p in pts:
                val = F(1)
                for g in grps:
                    s_g = sum(
                        terms[i][2][tuple(p[k] for k in terms[i][0])]
                        for i in subset if terms[i][1] == g
                    )
                    val *= max(F(0), F(1) - s_g)
                tot += val
            return tot / len(pts)

        full_set = set(range(len(terms)))
        z_full = Z(full_set)
        if z_full <= 0:
            raise RuntimeError("WLLL Z(S) <= 0")
        for i in full_set:
            if z_full < (1 - xs[i]) * Z(full_set - {i}):
                raise RuntimeError("WLLL ratio Z(S) >= (1 - x_i) Z(S \\ {i}) violated")
        passed += 1

    if passed < 300:
        raise RuntimeError(f"Only generated {passed} WLLL instances")
    return f"  [4. Exact Weighted LLL (Sec. 2)] PASS. {passed} exact Fraction product-space instances (0 violations)."


def check_joint_liveness_exact():
    rng = random.Random(202612285)
    trials = 4000
    for _ in range(trials):
        r = rng.randrange(2, 6)
        m = rng.randrange(2, 5)
        nv = rng.randrange(m, 7)
        t = rng.randrange(2, 4)
        words = set()
        while len(words) < t:
            vs = rng.sample(range(nv), m)
            words.add(tuple(sorted((v, rng.randrange(r)) for v in vs)))
        words = [dict(x) for x in words]
        b = max(len(set(A.items()) & set(B.items())) for A, B in combinations(words, 2))
        p = F(1, rng.choice([8, 20, 100]))
        pr = F(1)
        for v in range(nv):
            req = {w[v] for w in words if v in w}
            if len(req) == 1:
                pr *= (1 + p) / r
            elif len(req) == 2:
                pr *= p * F(2, r * (r - 1))
            elif len(req) > 2:
                pr = F(0)
        bound = (F(1, r) ** (m * t - b * comb(t, 2))) * ((1 + p) ** (m * t))
        if pr > bound:
            raise RuntimeError("Joint liveness eq. (4) violation")

    return f"  [5. Exact Joint Liveness Eq.(4)] PASS. {trials} exact Fraction word families r=2..5 (0 violations)."


def check_crossover_and_exponents():
    # large-r crossover table: r_* = (e * m * log m)^{1/(b-1)}
    expected = {
        (2, 10**3): 1.88e4,
        (2, 10**6): 3.76e7,
        (3, 10**3): 137.0,
        (3, 10**6): 6.13e3,
    }
    computed = {}
    for (b, m), ref in expected.items():
        rstar = (exp(1.0) * m * log(m)) ** (1.0 / (b - 1))
        computed[(b, m)] = rstar
        if abs(rstar - ref) / ref > 0.01:
            raise RuntimeError(f"crossover mismatch at b={b}, m={m}: got {rstar:.3e} vs {ref:.3e}")

    # Parameter algebra in powers of K:
    # w ~ m/K^140, g = K^50, T = K^20, u = K^-49, S = K^35/w, H0 = m/K^70
    exp_Tu = 20 - 49
    exp_wuS = -49 + 35
    exp_TwuS = 20 + exp_wuS
    exp_TwuS2 = 20 + 2 * exp_wuS
    exp_gpw_over_H0 = 50 - 140 + 70
    if (exp_Tu, exp_wuS, exp_TwuS, exp_TwuS2, exp_gpw_over_H0) != (-29, -14, 6, -8, -20):
        raise RuntimeError("Parameter exponent mismatch")

    # Section 8 length-tail constants:
    c_high = 7.0 - 8.0 * log(4.0)
    c_low = 3.0 * log(4.0) - 4.5
    if not (c_high < -4.0 and c_low < -0.3):
        raise RuntimeError("Section 8 length-tail constant failure")

    return (
        f"  [6. Crossover & Exponents] PASS. r_* table: "
        f"(b=2,m=1e3)->{computed[(2,10**3)]:.3g}, (b=2,m=1e6)->{computed[(2,10**6)]:.3g}, "
        f"(b=3,m=1e3)->{computed[(3,10**3)]:.3g}, (b=3,m=1e6)->{computed[(3,10**6)]:.3g}; "
        f"tail exponents {c_high:.3f} < 0 and {c_low:.3f} < 0."
    )


def run():
    msgs = [
        check_hard_round_veto(),
        check_deletion_coupling_with_intrablock_cycle(),
        check_q_monotonicity_exact(),
        check_weighted_lll_exact(),
        check_joint_liveness_exact(),
        check_crossover_and_exponents(),
    ]
    return "\n".join(msgs)


if __name__ == "__main__":
    print(run())
