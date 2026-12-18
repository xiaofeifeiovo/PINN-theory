# P-Accept Evaluation Report: One forcing, two roles in physics-informed operator learning

> **Protocol Status:** `STANDARD PROTOCOL VERIFIED` · `K=10` `topic_matched` peers · `M=3` permutations · vision `ON` · bidirectional A/B+B/A pairwise `ON` · mean topic similarity `0.116` · Peer sources arXiv Verified 10

## Executive Verdict & Positioning

### Positioning: **Strong Accept**  |  $P(\text{Accept}) = \mathbf{93.1\%}$ *(90% CI: [80.4%, 98.1%])*  |  Single-Shot Lottery $P_{\text{1-shot}} = \mathbf{75.6\%}$

```text
[ Reject ] ── [ Borderline Reject ] ── [ Borderline Accept ] ── [ Accept ] ── [ ★ STRONG ACCEPT ★ ]
```

> **Takeaway:** Top-tier standing well above accepted peers (competitive for Oral / Spotlight / Best Paper recognition).

| Metric | Value | Interpretation |
| :--- | :--- | :--- |
| **$P(\text{Accept})$ (Oracle Consensus Merit)** | **93.1%** *(90% CI: 80.4%–98.1%)* | **3.46×** the ICML base rate (26.9%) — de-noised probability of clearing the consensus bar ($s^* > \tau^*$, removing committee lottery noise $v_v/m_v$) |
| **Single-Shot Committee Lottery ($P_{\text{1-shot}}$)** | **75.6%** *(90% CI: 62.5%–85.2%)* | Expected single-submission outcome under noisy $m$-reviewer committee variance ($v_v/m_v$; Arbuzov et al., 2026) |
| **Positioning Tier** | **Strong Accept** (`+3.61` log-odds lift) | Cutoffs at ICML: Rej `<12.4%` · B-Rej `<30.4%` · B-Acc `<58.5%` · Acc `<77.1%` · Strong `≥77.1%` & Stage 2 `>50%` |
| **Target Venue** | **ICML** ($\pi_v = 26.9\%$ · review noise $v=2.85, m=3.5$ ($\gamma_v=0.970$)) | Benchmarked against $K = 10$ prior-year accepted peers ($M = 3$ permutations) |
| **Offline Evaluator** | `codex-cli:gpt-6.3-astra` | Strictly blind & offline (zero web search, automated leak audit passed) |
| **Signal Breakdown** | Listwise `98.2%` · Direct Pairwise `60.1%` | Fused with pairwise weight $\alpha_{pw} = 0.35$ |
| **Peer Alignment (Sanity Check)** | **N/A** (insufficient tier contrast) | Gate `INSUFFICIENT_TIERS`: no contrasted peer tiers (unverified) |
| **Stage 2 Top-Tier Standing** | **Accepted Score 65% (65th pct among 3 Best/Award + 7 Spotlight, #3.0/11 · outranked 2/3 Best/Award · raw 80%, prior-yr adj -0.79 · 2W 0T 1L duels)** | Benchmarked in parallel against disjoint top-tier peers (does not recalibrate $P(\text{Accept})$) · Stage 2 Peer Alignment `67%` (`D=+0.33`) |

---

## Dimension Standing vs. 10 Accepted ICML Peers

| Dimension | Peer Percentile | Visual Standing | Mean Rank (of 11) | Assessment |
| :--- | :---: | :--- | :---: | :--- |
| **Novelty** | **100.0%** | `████████████` | 1.00 | Top quartile of accepted |
| **Methodology** | **100.0%** | `████████████` | 1.00 | Top quartile of accepted |
| **Experiments** | **100.0%** | `████████████` | 1.00 | Top quartile of accepted |
| **Clarity** | **100.0%** | `████████████` | 1.00 | Top quartile of accepted |
| **Veto Resistance** | **100.0%** | `████████████` | 1.00 | Top quartile of accepted |
| **Overall** | **100.0%** | `████████████` | 1.00 | Top quartile of accepted |

- **Plackett-Luce Latent Margin ($\Delta_{PL}$):** `+4.112`
- **Cohort-Anchored Relative Score Z-Score:** `+2.57` (candidate `9.23` vs. ref mean `5.36`)
- **Permutation Stability ($\sigma_{perm}$):** `0.000`

---

## Direct Head-to-Head Pairwise Verification (Advocate + Skeptic)

- **Record vs. Stratified Accepted Anchors (`#2 / #5 / #8`):** **3 / 3 wins** (`100%`, mean dominance margin `+2.00` on $[-3, +3]$) · A/B+B/A swap-consistent `100%`

| Anchor Peer | Outcome | Margin | Verdict Summary |
| :--- | :---: | :---: | :--- |
| `ICML2026_2PFiFk3gWq` | **WIN** | `+2.0` | Paper_A offers multiple sharp, independently valuable theoretical results, particularly the fold transition law and worst-case metric distortion theorem, supported by convincing proofs. Paper_B demonstrates useful empirical improvements, but its narrower architectural novelty and overstated expressivity argument place it below Paper_A in scientific contribution. |
| `ICML2026_mqd3zyHQj9` | **WIN** | `+2.0` | Paper A provides multiple mathematically substantive results with sharp guarantees and convincing proofs, particularly the low-rank distortion theorem and nonlinear transition law. Paper B demonstrates meaningful practical gains, but its residual-reuse mechanism has more incremental novelty and its central invariance and safety claims exceed what the proposed statistical procedures establish. |
| `ICML2026_QEEwlgt8PI` | **WIN** | `+2.0` | Paper A delivers multiple independently substantive, sharp theoretical results with convincing proofs, particularly the fold-transition law and worst-case metric distortion. Paper B retains useful geometric and empirical contributions, but its central trade-off theorem provides substantially less mathematical insight than advertised, weakening the foundation of its main scientific claim. |

---

## Stage 2: Standing Among 10 Top-Tier ICML Best Paper & Spotlight Peers

> **Summary:** Accepted Score 65% (65th pct among 3 Best/Award + 7 Spotlight, #3.0/11 · outranked 2/3 Best/Award · raw 80%, prior-yr adj -0.79 · 2W 0T 1L duels) *(Stage 1 $P(\text{Accept})$ is untouched — Stage 2 evaluates relative standing within accepted papers.)*

| Dimension (vs. 10 Best Paper & Spotlight Peers) | Percentile | Visual Standing | Mean Rank (of 11) |
| :--- | :---: | :--- | :---: |
| **Novelty** | **80.0%** | `██████████░░` | 3.00 |
| **Methodology** | **100.0%** | `████████████` | 1.00 |
| **Experiments** | **100.0%** | `████████████` | 1.00 |
| **Clarity** | **90.0%** | `███████████░` | 2.00 |
| **Veto Resistance** | **100.0%** | `████████████` | 1.00 |
| **Overall** | **80.0%** | `██████████░░` | 3.00 |

### Top-Tier Head-to-Head Duels (`#2 / #5 / #8` Stratified Anchors)

| Peer | Tier | Draft first / second | Result | Mean margin |
| :--- | :---: | :---: | :---: | ---: |
| High-Accuracy Sampling for Diffusion Models and Log-Concave Distributions | Award | -2 / -2 | **LOSS** | `-2.0` |
| The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes | Award | +1 / +1 | **WIN** | `+1.0` |
| Spectral-Informed Neural Networks Outperform Spectral methods in High-dimensional PDEs | Spotlight | +2 / +2 | **WIN** | `+2.0` |

---

## Peer-Comparative Diagnostics & Actionable Revisions

- **Champion Defense (`strong_champion`):** A senior committee member could actively champion the sharp distortion construction and the rigorous exclusion of split transitions in the Maxwell law. The heterogeneous collection of standard identities and the limited connection between the scalar fold theorem and practical operator architectures weaken the case for Best Paper.
- **Veto Risk / Fatal Flaw Audit (`minor`):** No major technical or novelty veto flaws observed.

### Where Your Draft Beats Accepted Peers
- Theorem 2.2 proves the exact worst-case squared-risk distortion (b/a)², including matching lower constructions with injective source moments and strict weighted spectral gaps.
- Theorem 6.2 establishes the exact density-weighted Lipschitz transition cost using exterior anchors, ordered crossings, and a lower bound robust to middle-branch residence and backtracking.
- Theorem 4.2 provides a clean necessity-and-sufficiency argument for the energy exponent s = 1/2 under the intended rank constraint, with arbitrary leading projectors realized through explicit source moments.
- Theorems 1.3–1.4 distinguish noncommuting population flows from multiplier-restricted conditioning and establish the regularity transition with explicit polynomial decay exponents.

### Highest-Leverage Gaps & Revision Priorities
1. Theorem 4.2 must explicitly impose rank(G) ≤ r. Without that restriction its asserted minimizer and unique reciprocal exponent are incorrect.
2. A substantial fraction of the manuscript repackages classical regression, principal-component, Gaussian integration-by-parts, chaos, and convex-duality identities, making the apparent breadth of novelty larger than the actual research delta.
3. The conditioning and approximation conclusions depend strongly on the chosen operator coordinates and admissible trial classes. They do not establish corresponding optimization behavior for feature-learning neural operators.
4. The sharp fold analysis concerns a scalar cubic with a strictly positive continuous load density. Its extension to coupled equations, higher-dimensional forcing, or general bifurcation geometries remains unresolved.

### Blind Comparative Standing Notes
1. Sharp extremal constructions and rigorous matching transition bounds establish the cohort's strongest original scientific contribution, with a localized rank-constraint omission posing limited repair risk.
2. Sharp extremal constructions and a rigorous density-weighted transition law establish the cohort's strongest original scientific contribution, with only a localized rank-constraint omission threatening its formal correctness.
3. Sharp extremal constructions and rigorous matching transition bounds make this the clear standout, with a localized missing rank constraint readily repairable.

---

## Reference Pool & Protocol Receipt

| # | Prior-Year Accepted Peer | Tier | Blind Rank | Pages | Topic Sim | Source |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | RQ-MoE: Residual Quantization via Mixture of Experts for Efficient Input-Dependent Vector Compression | Poster | `#2.3` | 18 | `0.094` | arXiv Verified |
| 2 | TINNs: Time-Induced Neural Networks for Solving Time-Dependent PDEs | Poster | `#2.7` | 27 | `0.121` | arXiv Verified |
| 3 | FlowPET: Physics-Informed Symplectic Flow Matching for Low-Count PET Reconstruction | Poster | `#6.0` | 17 | `0.105` | arXiv Verified |
| 4 | A Geometric Lens on Physics-Aligned Data Compression | Poster | `#9.0` | 21 | `0.107` | arXiv Verified |
| 5 | Fractional is Better: Learnable Derivative Orders in Neural Operator Learning | Poster | `#5.3` | 37 | `0.197` | arXiv Verified |
| 6 | LithoDreamer: A Physics-Informed World Model for Multi-Stage Computational Lithography | Poster | `#11.0` | 18 | `0.088` | arXiv Verified |
| 7 | From Noise to Intent: Anchoring Generative VLA Policies with Residual Bridges | Poster | `#10.0` | 19 | `0.115` | arXiv Verified |
| 8 | Counterfactual Residual Data Augmentation for Regression | Poster | `#6.0` | 25 | `0.091` | arXiv Verified |
| 9 | Topology-Preserving Neural Operator Learning via Hodge Decomposition | Poster | `#8.0` | 32 | `0.172` | arXiv Verified |
| 10 | Unbiased and Second-Order-Free Training for High-Dimensional PDEs | Poster | `#4.7` | 29 | `0.075` | arXiv Verified |

---

*Note: Reported $P(\text{Accept})$ is the de-noised Oracle Consensus Merit probability—removing human $m$-reviewer lottery noise ($v_v/m_v$; Arbuzov et al., 2026) to estimate the probability that your manuscript clears the deterministic infinite-reviewer quality bar ($s^* > \tau^*$) while preserving the exact venue base rate $\mathbb{E}[P(\text{Accept})] = \pi_v$. Single-Shot Committee Lottery $P_{\text{1-shot}}$ shows the attenuated single-submission probability including human committee noise.*
