# The exact maximum in Kawabe's zero-cyclic equalization problem

**Authors:** Haobo Ma, Wenlin Zhang

We answer Kawabe's open question (arXiv:2612.05172v1, §8, p. 16) by showing that floor((n−2)²/4) simultaneous zero insertions per word suffice and are sometimes necessary at every length n ≥ 1. Two equal-weight binary words receive the same insertion vector and must agree up to rotation. We pair downward and upward crossings of the same height to shorten routes in Kawabe's transport graph. If each word has p ≥ 2 zeros and w ≥ 2 ones, allowing a choice of one symbol to insert throughout gives the sharp bound (p−1)(w−1).

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25582651](https://doi.org/10.5281/zenodo.25582651)
- Concept DOI: [https://doi.org/10.5281/zenodo.25582650](https://doi.org/10.5281/zenodo.25582650)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [kawabe-2026-zero-cyclic-equalization](https://mathesis-omega-research.apps.chrono-ai.fun/papers/kawabe-2026-zero-cyclic-equalization?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The exact maximum in Kawabe's zero-cyclic equalization problem. Mathesis, version 1. https://doi.org/10.5281/zenodo.25582651

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b446c5e534831e2e316b38e23949dfdcc9519b88/D5/S1/Words/ZeroCyclicEqualization/KawabeMaximum.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b446c5e534831e2e316b38e23949dfdcc9519b88/D5/S1/Words/ZeroCyclicEqualization/KawabeMaximum.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b446c5e534831e2e316b38e23949dfdcc9519b88/D5/S1/Words/ZeroCyclicEqualization/KawabeMaximum.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
