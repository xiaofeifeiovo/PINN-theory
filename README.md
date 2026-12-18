<img src="assets/icon.svg" width="64" height="64" alt="">

# One forcing, two roles in physics-informed operator learning

**Spectral dynamics, approximation geometry and branch selection**

[Read the paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [References](paper/references.bib) · [Numerical results](experiments/results.json)

## Abstract

A forcing function enters physics-informed operator training twice. It determines
the model input and supplies the residual target. Separating these roles reveals
why independent targets can preserve curvature while destroying identification,
why a low-rank residual fit selects principal components of the forcing, and how
partial observations change the learned solution. The paper derives the linear
population flow, sharp rank distortion and reciprocity conditions, Gaussian
chaos and non-Gaussian Stein identities, and finite-sample design rules. For a
cubic fold it proves a density-weighted Maxwell law for Lipschitz predictors,
including paths that visit the middle branch. Six numerical suites check the
identities and illustrate the limits of the approximations.

## Repository

| Path | Contents |
| --- | --- |
| [paper/main.pdf](paper/main.pdf) | Compiled manuscript |
| [paper/main.tex](paper/main.tex) | Complete text, proofs, tables and figure captions |
| [paper/references.bib](paper/references.bib) | BibTeX database |
| [paper/figures/](paper/figures/) | Six generated two-panel TikZ drawings |
| [experiments/run_all.py](experiments/run_all.py) | Standard-library numerical checks and figure generator |
| [experiments/results.json](experiments/results.json) | Computed data, checks and simulation estimates |

## Reproduce the numerical checks

From the repository root, run

```sh
python3 experiments/run_all.py
```

Use Python 3.9 or later with assertions enabled. The program needs no third-party
modules, network access, solver installation or external data. It writes paths
relative to the script, replaces the JSON and six TikZ files, and prints one
success line per suite. A run took about 24 seconds with CPython 3.12 on the
development machine. Simulations use local random generators with seeds 71
and 97. Last digits may vary across platforms.

| JSON key | Checks | Drawing |
| --- | --- | --- |
| `phase` | Rate transition, long-time exponents, supervised crossover, peak and notch | [phase.tex](paper/figures/phase.tex) |
| `rank` | Helmholtz resonance and weighted rank-two elliptic projection | [rank.tex](paper/figures/rank.tex) |
| `chaos` | Hermite energies, tangent gap, Gibbs and uniform Stein identities, Jensen bias | [chaos.tex](paper/figures/chaos.tex) |
| `channels` | Correlated corruptions, paired and Stein variances, Green-kernel prediction | [channels.tex](paper/figures/channels.tex) |
| `fold` | Free-endpoint path optimization, grid refinement and manufactured-state regression | [fold.tex](paper/figures/fold.tex) |
| `design` | Noisy least squares, trace allocation, rotated test moment, residual powers | [design.tex](paper/figures/design.tex) |

For reading the raw arrays, `rank.sweep` stores the power, relative risk and
relative asymmetry. The channel fits give correlation, fitted slope and Bayes
slope. The fold rows report the budget, scaled cost, scaled independent grid
floor, upward zero crossings and endpoint states. The design risks give
theory followed by Monte Carlo, and the projection ratios give condition
number, angular minimum relative to supervision and the population lower bound.
Section 9 specifies grids, model parameters and the simulation protocol.

These are controlled mathematical checks. The fold calculations have finite
state and load resolution. The fixed jump resolution used in the sweep
cannot establish convergence by itself. Theorem 6.2 proves the continuous
limit and Proposition 6.3 gives a sufficient joint grid refinement condition.
The multi-step spectral claim uses an observable adjoint eigenvector, with a
counterexample for the weaker right-eigenvector hypothesis.

## Rebuild the paper

The checked-in drawings allow a build without running Python. After changing
the experiments, regenerate them first. From the repository root, run

```sh
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

This produces `paper/main.pdf`. The build uses pdfLaTeX, BibTeX with
`plainnat`, Latin Modern, `geometry`, the AMS packages, `mathtools`,
`booktabs`, `natbib`, `hyperref` and TikZ with its color support.
There is no shell escape, external plotting backend or PGFPlots dependency.
