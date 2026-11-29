# Distinct products of orthogonality factors in Mehat's Euler magic matrix problems

Build the self-contained LaTeX source with Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, run `pdflatex -halt-on-error note.tex` twice with Latin Modern,
AMS LaTeX, geometry, booktabs, array, hyperref and xurl available. There is no
external bibliography file.

Run `python3 verify.py` to check the first four quaternion prefixes. The checker searches
for the least allowed parameter at each step, checks the new matrix times its
transpose exactly over the integers, and enumerates the indexed products of
entry squares independently of the product-set update. This checks all 9, 81,
729 and 6,561 products. For one list of factors of orders (4, 5, 6), the checker
also verifies the orthogonality identities, the height inequalities and all
14,400 indexed products. These are finite checks of the displayed constructions.

For the all-length existence and injectivity assertion of Mehat's Problem
9.2, see the pinned Lean declaration
[`OrthogonalityProducts.problem92`](https://github.com/the-omega-institute/trureturing/blob/54f8703855aabc3811eabb5784e8038e28572aa8/D5/S3/Arith/Mehat/OrthogonalityProducts.lean).
The bounds, the higher-order extension and order-two obstruction, and the
proper Euler magic corollary are written proofs in the note.

The note is licensed under CC BY 4.0.
