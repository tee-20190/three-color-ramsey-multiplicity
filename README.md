# Three-colour Ramsey multiplicity beyond the ordinary pivot recurrence

**Thomas Shanahan** · [ORCID 0009-0002-8914-5603](https://orcid.org/0009-0002-8914-5603)

Archived release [v1.0.0](https://github.com/tee-20190/three-color-ramsey-multiplicity/releases/tag/v1.0.0) · DOI [10.5281/zenodo.25735692](https://doi.org/10.5281/zenodo.25735692) · commit `3c35ddae4f7de48b93e3bb31ba17afb58e22d455`

How few monochromatic $t$-sets can a three-colouring of the edges of a large complete graph have? For the limiting minimum fraction $c_t^{(3)}$, we prove that $\limsup_{t\to\infty}(-\log c_t^{(3)})/t^2\le 2.11381$. In particular $c_t^{(3)}\ge 8.28^{-t^2}$ for all sufficiently large $t$. We first use ordinary pivots to identify the only possible expensive output colour. We then retain a second vertex set only if the local densities require it. The same walk supports several ways to count the final clique. For comparison we determine the exponential rate of Conlon’s multicolour recurrence for every fixed palette. Its three-colour base lies strictly between $8.321$ and $8.322$. Two exact rational computations check the finite inequalities.

## Manuscript

Read the [full argument](paper.md) or the [LaTeX source](src/paper.tex). Part A gives the proof strategy and finite quantifiers. Parts B–D establish the prefix, continuation and common score estimates. Part E evaluates the ordinary recurrence. Part F explains the rational enclosures. The bound is asymptotic and gives no practical threshold for the clique order.

## Reproduce the calculations

Run `python -B -S code/verify_all.py` with Python 3.10 or later. No installation, solver or network access is required. The program checks every file in `code/` against the manifest. Keep that directory free of extra files and redirect any output elsewhere.

| Check | Primary calculation | Independent implementation |
|---|---|---|
| Witness schema and final bounds | `verify.py` | `checks_recount.py` |
| Exponential, logarithm and integral bounds | `mathbounds.py` | `maths_recount.py` |
| Prefix inequalities | `verify_prefix.py` | `prefix_recount.py` |
| Price tests | `verify_book.py` | `book_recount.py` |
| Red completion | `verify_red.py` | `active_recount.py` |

Each implementation checks 74 prefix conditions, 832 price triples, 5,400 tensor coefficients, two rate brackets and the base conversion. Both reject all 24 mutations, for 48 rejections in total. See [the prefix witness](code/prefix.json) and [the schedule witness](code/book.json).

## Scope and disclosure

AI systems assisted with mathematical development, drafting, programming and checks of the argument. The accompanying programs verify finite inequalities. The analytic argument remains open to independent review. No peer review or proof-assistant verification is claimed.

## Licensing

[MIT](LICENSE) covers verification code. [CC BY 4.0](LICENSE-DATA) covers the witness data and documentation. [Separate terms](LICENSE-MANUSCRIPT) cover the manuscript and its sources.
