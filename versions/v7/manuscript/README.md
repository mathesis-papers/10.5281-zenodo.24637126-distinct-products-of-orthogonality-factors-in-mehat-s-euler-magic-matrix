# Quartic height bounds for Mehat’s Problem 9.2 on distinct products

Haobo Ma and Wenlin Zhang · 31 December 2026 · CC BY 4.0

## Build the note

The bibliography is in `note.tex`. Use Tectonic 0.17.0 with its default TeX bundle.

```sh
tectonic --untrusted note.tex
```

For a fixed build date, set `SOURCE_DATE_EPOCH=1798675200` and `TZ=UTC`.
Alternatively, use a current TeX Live installation with Latin Modern,
AMS LaTeX, booktabs, array, geometry, hyperref and xurl.

```sh
pdflatex -no-shell-escape -halt-on-error note.tex
pdflatex -no-shell-escape -halt-on-error note.tex
```

## Check the finite examples

Use Python 3.9 or later with the standard library. Both scripts compute
with integers or exact fractions.

```sh
python3 -B quartic.py > quartic.out
diff -u quartic.txt quartic.out
python3 -B verify.py > checks.out
diff -u checks.txt checks.out
```

* `quartic.py` checks the two families of Theorem 1. For four successive
  factors in each family it checks the parameter range, all row dot products,
  positivity of the squares, both height inequalities and injectivity. It
  compares each update of the weight set with a separate enumeration of all
  indexed products. The four counts are 9, 81, 729 and 6,561 for each family.
  At each line step it computes the largest admissible integer in `[-h,h]`,
  where `h = 9 + 72*m*m` and `m` is the current number of weights, by testing
  candidates in descending order. No line witness is supplied as an input.
  The line construction is from [Mehat’s December uniform package](https://github.com/Bome2017/euler-magic-powers-of-three-uniform/blob/ba03a2c6fae70b9f7f0e05694b1ad03566bae568/NOTE.md#L7-L17).
* `verify.py` and `checks.txt` are from [Ma and Zhang, v1](https://doi.org/10.5281/zenodo.24637127).
  For Theorem 2 the least admissible parameters for the first four steps are
  2, 3, 9 and 15. The checker verifies the Gram identities and independently
  enumerates all products at each step. For the mixed-order consequence of
  Theorem 4 it tests one list of orders (4, 5, 6), using exact elimination,
  row dot products, height comparisons and all 14,400 final products.
  Its fixed search seed is 92.

## Scope

Theorems 1 and 2 in [the 6 October 2026 paper by Momtaz](https://doi.org/10.5281/zenodo.23174020)
settle the two existence questions. The paper credits Anthropic’s Claude Opus 5.5
with proposing the private-prime construction and the Kronecker extension (p. 6). The two quartic estimates in Theorem 1
hold for arbitrary distinct positive real weights by the written arguments.
The examples above use positive integers.

The Lean declaration
[`OrthogonalityProducts.problem92`](https://github.com/the-omega-institute/trureturing/blob/54f8703855aabc3811eabb5784e8038e28572aa8/D5/S3/Arith/Mehat/OrthogonalityProducts.lean#L185-L188)
proves existence and injectivity for every positive length.
Mehat’s [`uniformEuler`](https://github.com/Bome2017/euler-magic-powers-of-three-uniform/blob/ba03a2c6fae70b9f7f0e05694b1ad03566bae568/audit/TensorBridge.lean#L19)
proves the Euler existence statement of Corollary 3. The note gives written
proofs of the bounds, the single sequence, the realization of the Euler
matrices using that sequence and the extension to other orders.

Copyright © 2026 Haobo Ma and Wenlin Zhang.
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
