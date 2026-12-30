#!/usr/bin/env python3
"""Independent encoding verifier (stdlib only).

For each case, recomputes from the definitions:
  - edge orbits under the stated rotation group on Z_v,
  - colouring representatives under the group (nontrivial colourings),
  - the covering clauses (an orbit is selected iff some edge in it is
    monochromatic for that colouring),
  - the weighted sequential-counter clauses for sum |orbit| <= K,
and compares the resulting clause multiset with the shipped CNF file.
Also: negative controls (a tampered clause must be detected), the
v=11/K=66 positive control (assignment in logs/orb11w.cadical.log must
give a cyclic-invariant 66-edge family with no proper 2-colouring),
and checks that the known 61-edge (v=15) / 57-edge (v=16) witnesses
shipped here are non-2-colourable but NOT rotation-invariant (so the
exclusions do not contradict the known upper bounds).
"""
import itertools
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = [  # (cnf file, v, rotation step, K)
    ("cnf/orb11w.cnf", 11, 1, 66),
    ("cnf/orb13w.cnf", 13, 1, 64),
    ("cnf/orb14w.cnf", 14, 1, 64),
    ("cnf/orb15w.cnf", 15, 1, 60),
    ("cnf/orb16w.cnf", 16, 1, 56),
    ("cnf/orb16g8w.cnf", 16, 2, 56),
    ("cnf/orb17w.cnf", 17, 1, 50),
]


def group(v, step):
    perms, s = [], 0
    while True:
        perms.append([(i + s) % v for i in range(v)])
        s = (s + step) % v
        if s == 0:
            return perms


def orbits(v, perms):
    seen, out = set(), []
    for e in itertools.combinations(range(v), 5):
        if e in seen:
            continue
        orb = sorted({tuple(sorted(p[i] for i in e)) for p in perms})
        seen.update(orb)
        out.append(orb)
    return out


def expected_clauses(v, step, K):
    perms = group(v, step)
    orbs = orbits(v, perms)
    reps = set()
    for mask in range(1, (1 << v) - 1):
        reps.add(min(sum(1 << p[i] for i in range(v) if mask >> i & 1)
                     for p in perms))
    clauses = []
    for mask in reps:
        lit = []
        for i, orb in enumerate(orbs):
            if any(sum(1 << j for j in e) & mask in (0, sum(1 << j for j in e))
                   for e in orb):
                lit.append(i + 1)
        clauses.append(tuple(lit))
    E = len(orbs)

    def S(i, j):
        return E + 1 + i * (K + 1) + j

    for i, orb in enumerate(orbs):
        w, x = len(orb), i + 1
        for j in range(K + 1):
            if i > 0:
                clauses.append((-S(i - 1, j), S(i, j)))
            if j < w:
                clauses.append((-x, S(i, j)))
            elif i > 0:
                clauses.append((-x, -S(i - 1, j - w), S(i, j)))
    clauses.append((-S(E - 1, K),))
    return orbs, clauses


def read_cnf(path):
    clauses, header = [], None
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("c"):
            continue
        if line.startswith("p"):
            header = line.split()
            continue
        nums = [int(t) for t in line.split()]
        assert nums[-1] == 0
        clauses.append(tuple(nums[:-1]))
    return header, clauses


def proper_2colorings(edges, v):
    return [mask for mask in range(1 << v)
            if all(0 < sum((mask >> i) & 1 for i in e) < 5 for e in edges)]


def main():
    for fname, v, step, K in CASES:
        orbs, exp = expected_clauses(v, step, K)
        header, got = read_cnf(ROOT / fname)
        assert int(header[2]) == len(orbs) + len(orbs) * (K + 1), fname
        assert int(header[3]) == len(got) == len(exp), fname
        assert Counter(got) == Counter(exp), f"clause mismatch {fname}"
        print(f"{fname}: v={v} step={step} K={K} orbits={len(orbs)} "
              f"sizes={sorted({len(o) for o in orbs})} clauses={len(got)} OK")
        # negative control: tampering must be detected
        bad = list(got)
        bad[0] = bad[0][:-1] if len(bad[0]) > 1 else (bad[0][0] + 1,)
        assert Counter(bad) != Counter(exp), "tamper not detected"
    print("negative controls: tampered CNF detected in all cases")

    # positive control v=11, K=66 (Witt design size): extract assignment
    orbs, _ = expected_clauses(11, 1, 66)
    assign = []
    for line in open(ROOT / "logs/orb11w.cadical.log"):
        if line.startswith("v "):
            assign += [int(t) for t in line.split()[1:] if int(t) != 0]
    chosen = [i for i in range(len(orbs)) if assign[i] > 0]
    edges = [e for i in chosen for e in orbs[i]]
    assert len(edges) == 66, len(edges)
    assert not proper_2colorings(edges, 11)
    print(f"positive control v=11: {len(chosen)} orbits, 66 edges, "
          "cyclic-invariant, no proper 2-colouring OK")

    # known witnesses: non-2-colourable, not rotation invariant
    for fname, v in [("witness_v15.txt", 15), ("witness_v16.txt", 16)]:
        edges = [tuple(map(int, l.split(",")))
                 for l in open(ROOT / fname) if l.strip()]
        assert not proper_2colorings(edges, v), fname
        rot = {tuple(sorted((i + 1) % v for i in e)) for e in edges}
        assert rot != set(edges), fname
        print(f"{fname}: {len(edges)} edges, no proper 2-colouring, "
              "not rotation-invariant OK")
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
