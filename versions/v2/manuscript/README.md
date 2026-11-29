# The cograph distance gap and multiplicity questions of Manna, Mandal and Tura

Build `note.pdf` with `tectonic note.tex` (Tectonic 0.17.0), or run
`pdflatex note.tex` twice. The bibliography is included in `note.tex`.

Run `python3 verify.py` with Python 3.10 or later and without `-O`. For
`r = 1, …, 8`, the checker constructs each distance matrix by breadth-first
search, checks all four-vertex subsets and the quotient row sums, and compares
the two characteristic polynomials at `2r+3` distinct integers, sufficient
for polynomials of degree at most `2r+2`. It checks both endpoint signs using
rational arithmetic. For each of 20 multipartite examples it checks every
four-vertex subset, checks the vicinal comparabilities, and computes the
distance multiplicity at `s−2` by exact elimination on the full matrix.

The linked Lean declaration `registered_family_counters_gap` gives a distance
eigenvalue in every open left neighborhood of −2, and `result` in that file
rules out a uniform left gap. `result` in the multiplicity file gives a finite
cotree criterion for attainment and an infinite family at width two. The
simple eigenvalue, bound and limit of Theorem 1 and the formula and families
of Theorem 2 and Corollary 3 follow from the written proofs.
