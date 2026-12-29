# A Full Logarithmic Degree Bound for Constraints with Bounded Literal Intersections

Thomas Shanahan · [ORCID 0009-0002-8914-5603](https://orcid.org/0009-0002-8914-5603)

Archived release [v1.0.0](https://github.com/tee-20190/bounded-literal-hypergraph-degree/releases/tag/v1.0.0) · DOI [10.5281/zenodo.25735685](https://doi.org/10.5281/zenodo.25735685) · commit `9e7ede93dfd623f9cbdbce92c97638753c42841f`

A literal is a variable together with a prescribed value. For a fixed bound b on shared literals and all sufficiently large word length m, the paper proves a counting bound for assignments avoiding forbidden words under an average-load condition with leading term r^(m-b) log m. The statement is uniform in the alphabet size r. For b >= 2 it improves on the plain local lemma only when r^(b-1) = O(m log m).

[Read the manuscript](paper.md) · [LaTeX source](src/paper.tex) · [Verification guide](code/VERIFICATION_README.md) · [Lean status](lean/README.md)

## Reproduce the finite checks

Use Python 3.10 or later with the standard library. From the repository root run

~~~sh
cd code
python -B -S verify_blocks.py
python -B -S -O verify_blocks.py
~~~

The runner checks the file manifest before replaying the suite. Keep the directory free of extra files. The verification guide explains the computations and their scope.

## Authorship and reuse

Thomas Shanahan directed this research. AI systems assisted with mathematical arguments, drafting, verification programs and error checking. The manuscript has not been peer reviewed. Computational checks cover selected finite instances and identities.

Code is licensed under MIT. Documentation and data are licensed under CC BY 4.0. The manuscript is copyright Thomas Shanahan, all rights reserved. See [LICENSE](LICENSE), [LICENSE-DATA](LICENSE-DATA) and [LICENSE-MANUSCRIPT](LICENSE-MANUSCRIPT).
