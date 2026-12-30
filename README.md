# Erdős #901 — no small rotation-invariant 5-uniform families without Property B

Finite partial result for Erdős problem #901 (Property B). This does
**not** resolve #901, does not improve any general bound on `m(5)` or on
the fixed-order numbers `m_v(5)`, and is not prize-eligible (#901 has no
prize in the sources checked). It rules out improving the known
fixed-order upper bounds at `v = 15, 16` by a rotation-invariant
construction, and gives the exact minimum size of a cyclic-invariant
non-2-colourable family at several orders.

## Definitions

A 5-uniform family has *Property B* if its vertices can be 2-coloured
so that no edge is monochromatic. `m_v(5)` is the minimum number of
edges in a 5-uniform family on exactly `v` vertices without Property B
(isolated vertices allowed). A family on `Z_v` is *cyclic-invariant* if
it is preserved by `x -> x+1 mod v`; it is *rotation-by-2 invariant*
(at `v = 16`) if preserved by `x -> x+2 mod 16` (a group of order 8).

Known frontier before this work (Ledesma Márquez, Dec 2026, Lean-checked,
EPAD submission qxbbf8 VERIFIED 2026-12-20): `37 <= m(5) <= 51`;
`m_11(5) = m_12(5) = 66`; `52 <= m_13(5), m_14(5) <= 65`;
`42 <= m_15(5) <= 61`; `42 <= m_16(5) <= 57`. The 61- and 57-edge
witnesses are shipped here (`witness_v15.txt`, `witness_v16.txt`, from
that package) and are verified non-2-colourable and not
rotation-invariant by `verify_encoding.py`.

## Result

No cyclic-invariant 5-uniform family without Property B exists with at
most `K` edges, for:

| v | K | consequence (orbit sizes) |
|---|---|---|
| 13 | 64 | cyclic-invariant minimum is at least 65 |
| 14 | 64 | at least 70 |
| 15 | 60 | at least 63 (orbit sizes 3 and 15; one 3-orbit) |
| 16 | 56 | at least 64 |
| 17 | 50 | at least 51 (see novelty note: a stronger statement is due to Wu–Peng) |

Additionally, at `v = 16` no family invariant under rotation by 2
(order-8 group, strictly weaker symmetry than full cyclic invariance)
with at most 56 edges is without Property B; such a family has at
least 64 edges.

In particular the known upper bounds `m_15(5) <= 61` and
`m_16(5) <= 57` cannot be improved to 60 / 56 by any cyclic-invariant
construction (nor, at `v = 16`, by any rotation-by-2 invariant one).
Whether `m_15(5) <= 60` or `m_16(5) <= 56` by a non-symmetric family
remains open; heuristic and exact searches for such witnesses in this
batch (weighted focused local search, CP-SAT, Kissat on the full
encoding) found none and proved nothing either way.

## Method and certificates

For each case the search space is the set of edge-orbits under the
rotation group. A CNF encoding (`gen_orbit_cnf2.py`, files in `cnf/`)
has one variable per orbit, one clause per orbit of nontrivial
2-colourings (some selected orbit must contain a monochromatic edge for
that colouring), and a weighted sequential counter for
`sum |orbit| <= K`. All six CNFs are UNSAT:

- Kissat and CaDiCaL independently return UNSATISFIABLE on every case
  (`logs/`).
- DRAT proofs for the three main cases (`v=15`, `v=16` cyclic,
  `v=16` rotation-by-2) are in `proofs/` (gzipped) and were checked
  with drat-trim: `s VERIFIED` (`logs/*.dratcheck.log`).
- `verify_encoding.py` (stdlib only) independently recomputes the
  orbits, colouring representatives and clauses from the definitions
  and compares clause multisets with the shipped CNFs; it also runs
  negative controls (tampered CNF detected), a positive control
  (`v=11, K=66` is SAT and the extracted family is a cyclic-invariant
  66-edge non-2-colourable family, the Witt design size), and checks
  the shipped 61/57 witnesses.

## Reproduce

```
python3 verify_encoding.py          # encoding + controls, ~2 min
sha256sum -c SHA256SUMS
# regenerate a CNF, e.g.:
python3 gen_orbit_cnf2.py 15 rot1 60 /tmp/orb15w.cnf
# solve (any SAT solver), e.g. Kissat / CaDiCaL:
kissat cnf/orb15w.cnf               # UNSATISFIABLE
cadical -n cnf/orb15w.cnf proof.drat
drat-trim cnf/orb15w.cnf proof.drat # s VERIFIED
```

Computation was run with `nice -n 10` on 2026-12-30.

## Authorship and disclosure

David Balsa <davidbp87@gmail.com>. Consent: yes. AI disclosure: Muse
(Meta) Spark 1.3. David authorised the work and did not personally
check the mathematics. No peer review.
