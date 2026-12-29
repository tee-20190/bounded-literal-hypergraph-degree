# Verification Suite (`code/`) — Full-Log Bounded-Literal Degree Bound

This directory is a self-contained, **pure Python standard-library** verification suite scoped strictly to the full-logarithmic bounded-literal-intersection manuscript (`../paper.md` / `../src/paper.tex`). No third-party packages are required, and **zero `assert` statements** appear in any module, so execution is identical under both standard and optimized Python modes.

## Quick Clean-Room Replay

```bash
python -B -S verify_blocks.py
python -B -S -O verify_blocks.py
```

Both invocations must exit with status code `0` (`RC=0`).

## Scope & Honest Separation of Controls

Finite computation verifies exact finite block-decision and repeated-block identities, deterministic hard-round veto preservation, multi-round deletion coupling with intra-block short cycles, exact `Fraction` $Q$-monotonicity, exact weighted local lemma instances, exact joint liveness (4), and the large-$r$ crossover table and parameter exponents; it does **not** simulate the asymptotic cooling schedule or entropy bookkeeping, which rest on the written proof. No formal proof is distributed (see `../lean/README.md`).

1. **Dual-Route Exact Block & Geometry Verification (`block_a.py`, `block_b.py`, `block_verify.py`):**
   - Two independent implementations (`block_a.py`, `block_b.py`) enumerate all 3,072 deletion/hard-round transitions on a 3-clause system sharing a 2-element block and all 3,375 three-clause ordered incidence systems on 4 variables, cross-checking against each other and the pinned ledger.
2. **Separated Ledger Witness-Pinning vs. Mathematical Countertests (`negative_controls.py`):**
   - **Ledger Pinning Controls:** 52 ledger entry corruptions / 104 independent route rejections (testing ledger pinning, *not* theorem counterexamples).
   - **Mathematical Countertests (ledger-free):**
     - Both routes independently confirm 1,913 of 3,375 three-clause systems refute replacing repeated blocks by ordinary repeated incidences.
     - Explicit 2-variable, 1-clause hard-round counterexample proving that dropping the block-aware veto breaks a satisfied clause (`(1,1) -> (0,0)`), while the block-aware veto preserves it (`(1,1) -> (1,1)`).
3. **Exact Property & Analytic Stress Suite (`property_stress.py`):**
   - **Hard-Round Veto & Flag Recovery:** 10,000 random block-partitioned hard rounds with arbitrary overlaps (0 broken clauses, 0 flag-recovery failures; >500 broken rounds without veto).
   - **Deletion Coupling with Intra-Block 4-Cycle:** 10,000 multi-round (2 soft + 2 hard) simulations (800,000 checks) on a 5-clause system containing an allowed 4-cycle inside block `{0, 1}`: 0 failure-implication errors, 0 exterior-block disagreements while stationary, plus positive own-block disagreements confirming own-block mates must be ignored.
   - **Exact $Q$-Monotonicity:** 2,000 exact `Fraction` correlated-block laws confirming $Q$ is coordinatewise nonincreasing in rates.
   - **Exact Weighted Local Lemma (Section 2):** 300 exact `Fraction` product-space instances verifying $Z(S) > 0$ and $Z(S) \ge (1 - x_i)Z(S \setminus \{i\})$.
   - **Exact Joint Liveness Eq. (4):** 4,000 exact `Fraction` word families ($r = 2 \dots 5$, including conflicting symbols) verifying eq. (4) with 0 violations.
   - **Large-$r$ Crossover & Parameter Algebra:** Verifies exact crossover thresholds $r_* = (e m \log m)^{1/(b-1)}$ (`1.88e4`, `3.76e7`, `137`, `6.13e3`), parameter exponents in powers of $K$, and Section 8 length-tail constants ($7 - 8\log 4 < 0$, $3\log 4 - 4.5 < 0$).

## Integrity Checksums

SHA-256 checksums for all payload files in this directory are recorded in `SHA256SUMS.txt` and checked automatically by `verify_blocks.py`.
