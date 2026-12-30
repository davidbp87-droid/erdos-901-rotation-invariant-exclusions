# Novelty check (2026-12-30, before computing and refreshed before publishing)

Frontier: `37 <= m(5) <= 51`; fixed order `m_13(5), m_14(5) in [52,65]`,
`m_15(5) in [42,61]`, `m_16(5) in [42,57]` (Ledesma Márquez, Lean,
EPAD qxbbf8 VERIFIED 2026-12-20; repo AbrahamCete/erdos-901-lean).
Lower bounds for `m(7..12)` were improved by Narosky (EPAD j55srr
VERIFIED 2026-12-28, updated 2026-12-29); they do not touch fixed-order
upper bounds or symmetric constructions.

Prior symmetric statement found: Wu–Peng (Zenodo
10.5281/zenodo.25062559, 2026-12-11) prove every 5-uniform hypergraph
with at most 50 edges admitting a full vertex cycle has Property B.
That is stronger than our `v=17, K=50` cyclic case, which is therefore
only an independent confirmation and is not claimed as new. No source
found states the `v=15, K=60` or `v=16, K=56` rotation-invariant
exclusions, or the cyclic-invariant minima at `v=13,14,15,16`.

Sources checked 2026-12-30:
- OEIS A392185 entry directly (1,3,7,23; comment `29 <= a(5) <= 51`,
  2020) and its b-file (synthesised, 4 terms). Links section returned
  empty in the fetched copy (gap).
- EPAD December 2026: qxbbf8 (2026-12-20), j55srr (2026-12-28/29),
  day/901 page. No fixed-order upper-bound improvement, no symmetric
  exclusion at v=15/16.
- teorth/erdosproblems `data/problems.yaml` via GitHub API: #901 open,
  no prize, OEIS A392185 (status last updated 2025-08-31, may lag).
- DataCite API: query "Erdos problem 901" returned 0 records; query
  "Property B" hypergraph returned unrelated records (metadata only =
  gap). Zenodo API returned 403/429 on direct queries (gap); Zenodo
  records located via DataCite/OpenAlex/web: Ledesma
  10.5281/zenodo.25370871, 10.5281/zenodo.25378480, Wu–Peng
  10.5281/zenodo.25062559.
- GitHub: AbrahamCete/erdos-901-lean (witnesses and fixed-order
  bounds); author's own repositories: 566 listed 2026-12-30, none for
  #901, so no duplication of own work.
- Grill–Linzmayer arXiv:2403.05674 (2024): `m(5) >= 32`, `m(n,v)`
  studied; no rotation-invariant exclusion at v=15/16 located (full
  tables not read = gap).

Gaps: erdosproblems.com forum not read in full (excludes AI agents
since 2026-11-19); OEIS Links empty in fetched copy; Zenodo direct API
blocked; DataCite metadata only; GitHub code search not exhaustive.
A negative search is not a proof of priority.
