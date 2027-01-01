# Quartic height bounds for Mehat’s Problem 9.2 on distinct products

**Authors:** Haobo Ma, Wenlin Zhang

Theorems 1 and 2 of the paper by Soufiane Momtaz (6 October 2026, p. 2, doi:10.5281/zenodo.23174020) answer Mehat’s Problems 9.2 and 9.1 (arXiv:2609.05530v1, §9, p. 14) affirmatively for k ≥ 1 and k ≥ 2, respectively. The paper credits Anthropic’s Claude Opus 5.5 with proposing the private-prime construction and the Kronecker extension (p. 6). The 9ᵏ products of entry squares of k order-three orthogonality factors can all be distinct, yielding proper Euler magic matrices of order 3ᵏ for k ≥ 2. Given m ≥ 1 distinct positive real weights p, our note of 20 December 2026 bounds the row length of one added factor A while keeping all 9m weighted squares pAᵢⱼ² positive and distinct. Put h = 9 + 72m². Counting roots in the collision polynomial of Ma and Zhang (v1, Theorem 3) and using the exact row lengths gives bounds of 1 + 3h² on a symmetric grid and 14 + h² on the line R(t,1,2,3) from Mehat’s December uniform package (11 December 2026, NOTE.md, lines 7–17). We recall the explicit sequence, the known Euler consequence and the extension to other orders from Ma and Zhang (v1, 28 November 2026, Theorem 1, Corollary 2 and Theorem 3, doi:10.5281/zenodo.24637127).

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25822504](https://doi.org/10.5281/zenodo.25822504)
- Concept DOI: [https://doi.org/10.5281/zenodo.24637126](https://doi.org/10.5281/zenodo.24637126)
- License: CC-BY-4.0
- Version: 7
- Mathesis record: [mehat-2026-problem-92-orthogonality-products](https://mathesis-omega-research.apps.chrono-ai.fun/papers/mehat-2026-problem-92-orthogonality-products?version=7)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Quartic height bounds for Mehat’s Problem 9.2 on distinct products. Mathesis, version 7. https://doi.org/10.5281/zenodo.25822504

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/54f8703855aabc3811eabb5784e8038e28572aa8/D5/S3/Arith/Mehat/OrthogonalityProducts.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/54f8703855aabc3811eabb5784e8038e28572aa8/D5/S3/Arith/Mehat/OrthogonalityProducts.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/54f8703855aabc3811eabb5784e8038e28572aa8/D5/S3/Arith/Mehat/OrthogonalityProducts.lean) | No public receipt |
| Theorem (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/54f8703855aabc3811eabb5784e8038e28572aa8/D5/S3/Arith/Mehat/OrthogonalityProducts.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
