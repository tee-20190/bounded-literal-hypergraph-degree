"""Master clean-room runner for the Full-Log Bounded-Literal Degree Bound suite.

Runs cleanly with zero third-party dependencies and zero `assert` statements under both:
    python -B -S verify_blocks.py
    python -B -S -O verify_blocks.py
"""
import ast
from hashlib import sha256
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "SHA256SUMS.txt"


def check_sources_and_manifest():
    sources = sorted(ROOT.glob("*.py"))
    for path in sources:
        tree = ast.parse(path.read_text(encoding="utf8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Assert):
                raise RuntimeError(f"assert statement found in {path.name}")
    print(f"PASS source scan (0 asserts) | {len(sources)} Python modules")
    if MANIFEST.exists():
        entries = {}
        for line in MANIFEST.read_text(encoding="ascii").splitlines():
            m = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9_.\-]+)", line)
            if not m or m[2] in entries:
                raise RuntimeError(f"Malformed manifest entry: {line}")
            entries[m[2]] = m[1]
        actual = {p.name for p in ROOT.iterdir() if p != MANIFEST and p.is_file()}
        if actual != set(entries):
            raise RuntimeError(f"Manifest file mismatch: expected {sorted(entries)}, got {sorted(actual)}")
        for name, digest in entries.items():
            got = sha256((ROOT / name).read_bytes()).hexdigest()
            if got != digest:
                raise RuntimeError(f"SHA256 mismatch for {name}")
        print(f"PASS SHA256 manifest | {len(entries)} files verified")


def main():
    if sys.version_info < (3, 10):
        raise RuntimeError("Python 3.10+ required")
    sys.dont_write_bytecode = True
    check_sources_and_manifest()

    import block_verify
    import negative_controls
    import property_stress

    print("\n=== 1. Dual-Route Exact Block Decisions & Repeated-Block Verification ===")
    print(block_verify.run())

    print("\n=== 2. Separated Integrity Controls vs. Mathematical Countertests ===")
    print(negative_controls.run())

    print("\n=== 3. Exact Property, Intra-Block Coupling, WLLL & Crossover Stress Suite ===")
    print(property_stress.run())

    print("\nALL BLOCKS VERIFICATION CHECKS PASSED (RC=0).")


if __name__ == "__main__":
    main()
