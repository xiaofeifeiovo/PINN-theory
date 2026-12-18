# AGENTS.md — PINN-theory

Agent working guide and continuity checkpoint for **One forcing, two roles in physics-informed operator learning** (*Spectral dynamics, approximation geometry and branch selection*).

---

## 1. Current Status & Where We Stopped

- **Checkpoint date:** 2026-12-15 (documented 2026-12-19)
- **Target venue:** `ICML 2027`
- **Active background / scheduled tasks:** None (the earlier GPT quota-reset timer was cancelled per user request).
- **Git working tree:** Branch `main`. Baseline manuscript, numerical suite, Round 1 P-Accept reports, and this checkpoint document are committed at the Round 1 baseline; no partial Round 2 edits exist.

### Completed Milestones

1. **Baseline manuscript complete (`paper/main.pdf`, 29 pages):**
   - Full LaTeX source ([paper/main.tex](paper/main.tex), 1,798 lines), BibTeX ([paper/references.bib](paper/references.bib)), and 6 generated two-panel vector TikZ figures in [paper/figures/](paper/figures/).
   - Covers 9 sections + Introduction/Conclusion: linear population flow & spectral phase transition (`Sec. 1`), low-rank metric selection & sharp `(b/a)^2` distortion (`Sec. 2`), Gaussian chaos / Stein / Gibbs derivative identification (`Sec. 3`), variational training & reciprocity (`Sec. 4`), observation channels & finite samples (`Sec. 5`), cubic fold & density-weighted Maxwell law (`Sec. 6`), repeated correction & Gelfand spectral radius (`Sec. 7`), source distribution design (`Sec. 8`), and numerical verification (`Sec. 9`).
2. **Reproducible zero-dependency numerical suite complete (`experiments/run_all.py`):**
   - Six suites (`phase`, `rank`, `chaos`, `channels`, `fold`, `design`) with assertions enabled, outputting [experiments/results.json](experiments/results.json) and all 6 TikZ figures in `paper/figures/`.
3. **P-Accept v3.0 installed & Round 1 blind peer-anchored review completed:**
   - Installed locally at `/home/feifeishomeserver/repos/P-Accept` (CLI symlinked at `~/.local/bin/p-accept`; skills registered across agent configs).
   - Evaluated [paper/main.pdf](paper/main.pdf) under the strict standard protocol (`K=10` topic-matched `ICML 2026` accepted peers, `M=3` permutations, vision ON, bidirectional A/B+B/A pairwise duels ON, offline evaluator `codex-cli:gpt-6.3-astra`), plus automatic Stage 2 against 3 `ICML 2026` Best/Award + 7 Spotlight peers.
   - Reports archived untouched in [reviews/p_accept_round1.pdf](reviews/p_accept_round1.pdf), [reviews/p_accept_round1.md](reviews/p_accept_round1.md), and [reviews/p_accept_round1.json](reviews/p_accept_round1.json).
   - **Round 1 Headline Metrics:**
     - **Stage 1 (vs. 10 `ICML 2026` accepted peers):** **Strong Accept**, $P(\text{Accept}) = 93.1\%$ (90% CI `[80.4%, 98.1%]`), single-shot lottery $P_{\text{1-shot}} = 75.6\%$, mean rank `#1.0/11` on all 6 dimensions, `3/3` swap-consistent pairwise wins (`+2.0` margin each).
     - **Stage 2 (vs. 3 Best/Award + 7 Spotlight):** `#3.0/11`, **Accepted Score 65%**, outranked `2/3` Best/Award papers, `2W–0T–1L` duels (`Novelty #3.0/11`, `Clarity #2.0/11`, other four `#1.0/11`; lost `-2.0` to *High-Accuracy Sampling for Diffusion Models and Log-Concave Distributions*).

### Exact Stopping Point

- After Round 1 completed, a full revision pass targeting the 4 highest-leverage P-Accept criticisms was delegated to `codex:gpt-6.3-astra` (`ultra`), which **failed immediately due to Codex quota exhaustion** before making any edits.
- **No partial edits exist** in `paper/` or `experiments/`; the codebase sits cleanly at the exact Round 1 baseline.
- **Next step when resuming:** Execute the 4-part revision roadmap below (Section 2), independently verify all proofs and experiments, and run **P-Accept Round 2** (saving to `reviews/p_accept_round2.*`) to measure the lift in Stage 2 Novelty/Clarity and overall standing.

---

## 2. Resume Plan: Round 1 → Round 2 Revision Roadmap

All four items come directly from [reviews/p_accept_round1.md](reviews/p_accept_round1.md) ("Highest-Leverage Gaps & Revision Priorities").

### Upgrade A — Fix Theorem 4.2 Formal Bug & Full Hypothesis Audit (Critical)
1. **Theorem 4.2 (`\label{th:recip}`, `paper/main.tex` ~L788):** Explicitly add the rank constraint $\operatorname{rank}(G) \le r$ to the minimization of $\mathcal{J}_s = \mathbb{E}\|L^{s-1}(LG(f)-f)\|^2$ (and note equivalence over $r$-dimensional trunks with arbitrary measurable branches, matching Section 2). As currently written without $\operatorname{rank}(G) \le r$, the unrestricted minimizer is $G = L^{-1}$ (symmetric for all $s$), making the literal statement false.
2. **Line-by-line audit:** Check every `theorem`, `proposition`, and `lemma` statement in [paper/main.tex](paper/main.tex) to ensure zero omitted hypotheses, explicit domains/admissibility sets, and self-contained statements.

### Upgrade B — Rebalance Theorem Hierarchy & Sharpen the Novelty Delta
1. **Separate setup identities from main results:** Demote straightforward specializations of classical results (regression orthogonality, PCA/Baldi–Hornik, Gaussian integration by parts / Malliavin, Fenchel–Young duality, Vincent DSM, etc.) to `proposition` or `lemma` with crisp attribution. Reserve `theorem` strictly for the genuinely new sharp extremal, uniqueness, phase-transition, coupled-bifurcation, observability, and design theorems:
   - Sharp low-rank worst-case distortion $(b/a)^2$ with injective source-moment constructions (`th:sharp`);
   - Unique reciprocal power $s=1/2$ under $\operatorname{rank}(G) \le r$ (`th:recip`);
   - Noncommuting population flow, $\alpha = 2m$ phase transition, $\alpha > m$ supervised crossover, and conditioning threshold (`th:flow`, `th:phase`);
   - General bistable density-weighted Maxwell law + new coupled multi-dimensional fold law (`Sec. 6`);
   - Infinite-dimensional Gelfand spectral radius with adjoint observability & weighted-shift counterexample (`th:gelfand`);
   - Noncommuting $\kappa^2/4$ design impossibility & multi-regime optimal source designs (`Sec. 8`);
   - Crisp, distinct PINO-specific chaos-tangent and Stein-kernel/Gibbs characterizations (`Sec. 3`).
2. **Introduction roadmap:** Add a concise *Novelty & Structure Roadmap* (or compact table) distinguishing specialized classical identities from new sharp theorems.
3. **Related work polish:** Expand framing of the two-role perspective (e.g., right- vs. left-inverse operator learning, paired input perturbation, PIML numerical analysis, self-supervised inverse problems). **Always verify exact bibliographic details (authors, year, venue, arXiv ID) before adding any entry to [paper/references.bib](paper/references.bib).**

### Upgrade C — Generalize Section 6 (General Bistable Folds + Coupled Multi-Dimensional / Semilinear Elliptic Systems)
1. **General smooth bistable fold (upgrade Theorem 6.2, `\label{th:maxwell}`):**
   - Extend from $q(a) = a^3 - a$ to general coercive $q \in C^2(\mathbb{R})$ with two turning points $a_- < a_+$, $q' > 0$ on $(-\infty, a_-) \cup (a_+, \infty)$, $q' < 0$ on $(a_-, a_+)$, and fold values $c_- := q(a_+) < q(a_-) := c_+$ (verify nondegeneracy requirements for the delay-chord bound).
   - Keep $q(a) = a^3 - a$ with $K(0) = 16/105$ as an explicit worked corollary.
2. **New Theorem — Coupled multi-dimensional & semilinear elliptic systems with transverse excursions:**
   - Analyze coupled nonlinear operators $\mathcal{N}(a,v) = (q(a) + \varepsilon g(a,v),\, L_\perp v + \varepsilon h(a,v))$ on $\mathbb{R} \times V_\perp$ (with concrete application to Galerkin-projected semilinear elliptic PDE $-u'' - \lambda u + u^3 = f$ on $(0,\pi)$ with Dirichlet BCs).
   - Under spectral-gap dominance $\alpha_0 := \gamma_\perp - \varepsilon L_h > 0$ (where $\gamma_\perp = \|L_\perp^{-1}\|^{-1}$) and $\beta_0 := \varepsilon L_g$, eliminate $v = \psi(a, f_\perp)$ to get reduced bistable map $\tilde q(a; f_\perp)$ and prove:
     - **Excursion-resistant lower bound** via pointwise residual bound $\frac{\alpha_0^2}{\alpha_0^2+\beta_0^2}|\tilde q(r;f_\perp)-c|^2$ and slicewise Fubini application of the general bistable Maxwell law;
     - **Matching slow-manifold upper bound** by setting $w = \psi(r, f_\perp)$, losing only the Lipschitz budget factor $\sqrt{1 + \operatorname{Lip}_a(\psi)^2}$;
     - **Asymptotic sharpness:** both bounds converge to the exact integrated Maxwell action as $\varepsilon / \gamma_\perp \to 0$.
   - State localization/clipping hypotheses explicitly and verify numerically on a coupled 2-mode semilinear elliptic system.

### Upgrade D — Empirical Bridge to Feature-Learning Nonlinear Neural Operators (Suite 7)
Add a deterministic, pure-stdlib **Suite 7 (`neural`)** to [experiments/run_all.py](experiments/run_all.py), generate [paper/figures/neural.tex](paper/figures/neural.tex), and discuss honestly in Section 9 (reporting exact hyperparameters, seeds, agreements, and finite-width/nonconvex deviations):
1. **Nonlinear spectral / FNO-style block** (Fourier linear + $\tanh$ mixing + spectral layer, trained by Adam/SGD) on 1D periodic Poisson ($m=1$) for $\alpha \in \{1, 2, 3\}$: test whether the $\alpha = 2m$ spectral-bias inversion carries over under feature learning.
2. **Nonlinear DeepONet** (MLP branch + learnable trunk of width $r=2$) on the variable-coefficient Dirichlet PDE for $s \in \{0, 0.5, 1\}$: measure test solution risk and exact input-output Jacobian reciprocity asymmetry $\|J_G - J_G^\top\|_F / \|J_G\|_F$.
3. **Lipschitz-controlled nonlinear MLP** on the scalar cubic fold and coupled 2-mode semilinear elliptic PDE: compare learned switching location against the density-weighted Maxwell law and contrast with manufactured-state (left-inverse) MLP training.

### Post-Revision Verification & Round 2 Blind Review
1. Independently check every new/edited proof and run `python3 experiments/run_all.py` + clean 4-pass LaTeX build.
2. Run **P-Accept Round 2** against [paper/main.pdf](paper/main.pdf) (saving outputs to `reviews/p_accept_round2.{pdf,md,json}` without modifying `reviews/p_accept_round1.*`), reusing the cached peer profiles and isolated `refs_ICML_2026` directory below.

---

## 3. Repository & External Resource Map

### Workspace (`/home/feifeishomeserver/PINN-theory`)
| Path | Description |
| :--- | :--- |
| [paper/main.tex](paper/main.tex) | Full LaTeX manuscript (1,798 lines) |
| [paper/main.pdf](paper/main.pdf) | Compiled 29-page PDF |
| [paper/references.bib](paper/references.bib) | BibTeX references (`plainnat`) |
| [paper/figures/](paper/figures/) | 6 generated TikZ panels (`phase`, `rank`, `chaos`, `channels`, `fold`, `design`) |
| [experiments/run_all.py](experiments/run_all.py) | Pure-stdlib Python 3.9+ numerical verification & TikZ figure generator |
| [experiments/results.json](experiments/results.json) | Regenerated numerical verification outputs |
| [reviews/p_accept_round1.pdf](reviews/p_accept_round1.pdf) | Round 1 P-Accept visual dashboard PDF (do not overwrite) |
| [reviews/p_accept_round1.md](reviews/p_accept_round1.md) | Round 1 P-Accept markdown diagnostics (do not overwrite) |
| [reviews/p_accept_round1.json](reviews/p_accept_round1.json) | Round 1 P-Accept raw structured evaluation (do not overwrite) |
| [README.md](README.md) | Public repository overview & reproduction instructions |
| [assets/icon.svg](assets/icon.svg) | Repo icon |

### External P-Accept Paths (Keep Outside Git Repo)
- **P-Accept installation & CLI:** `/home/feifeishomeserver/repos/P-Accept` (`~/.local/bin/p-accept`)
- **SHA-256 peer evaluation cache:** `/home/feifeishomeserver/.cache/p-accept/eval_cache.jsonl`
- **Isolated Round 1 `ICML 2026` peer PDFs (for Round 2 reuse):** `/home/feifeishomeserver/.t3/userdata/providers/antigravity/ac0a3dfd6dddb20962cecff6ee5fe65e19d3923be20e52c5ab52ff877f7e4c32/antigravity-acp/brain/9c558973-65db-4e67-b5c3-c845cfe71517/scratch/refs_ICML_2026`

---

## 4. Build, Verification & Hygiene Rules

### Run Numerical Checks & Regenerate Figures
```sh
python3 experiments/run_all.py
```
- **Strict constraint:** Python 3.9+ standard library **only** (tested on Python 3.12.3). No NumPy, PyTorch, SciPy, network access, or external plotting backends.
- Run **with assertions enabled** (do not pass `-O`). Keep total runtime reasonable (~24s currently; target < 60s even after adding Suite 7).

### Compile the Manuscript
```sh
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```
- Uses TinyTeX at `~/.local/bin/pdflatex` and `~/.local/bin/bibtex`.
- **Allowed LaTeX packages:** `lmodern`, `geometry`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `booktabs`, `tikz`, `natbib` (`plainnat`), `hyperref`. **Do not add `pgfplots`, `cleveref`, or shell-escape dependencies.**
- **Clean build bar:** zero LaTeX errors, zero BibTeX warnings, zero undefined citations/references, zero Overfull/Underfull box warnings. Remove transient build artifacts (`main.aux`, `main.bbl`, `main.blg`, `main.log`, `main.out`) after verifying a clean build.

### Repo & Scientific Hygiene
- **Never overwrite `reviews/p_accept_round1.*`** — keep Round 1 intact for Round 1 vs. Round 2 comparison.
- **Never store downloaded peer PDFs (`refs_ICML_2026/`) inside the git repo.**
- **Update [README.md](README.md)** whenever paper sections, suites, or figures change.
- **Mathematical honesty:** state exact assumptions (domains, rank constraints, localization/clipping), avoid overclaiming beyond proved/tested regimes, and verify every new BibTeX entry against primary sources.
