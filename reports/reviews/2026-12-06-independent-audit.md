# Independent Scientific & Technical Audit (6 December 2026)

**Date:** 6 December 2026 · **Author:** Libor “Burny” Burian (Hypercurious Lab) · **Deviation:** [D16](../deviations.md#d16-2026-12-06-after-the-results-independent-full-repository-scientific-and-technical-audit-cpu-only)

## 1. Executive summary

An independent, strictly CPU-only (`CUDA_VISIBLE_DEVICES=""`) audit was conducted blind to all prior entries in `reports/reviews/`. The audit examined every source module in `src/neurotopo/`, utility script in `scripts/`, result table and JSON in `results/`, report and template in `reports/`, documentation page and interactive HTML/JS explorer in `docs/`, all 22 static PNG figures and 4 animated GIFs in `docs/figures/`, `README.md` / `README.template.md`, `paper/` (`main.template.tex`, `main.tex`, `references.bib`, `generated/numbers.tex`, `main.pdf`), the Hugging Face dataset card (`src/neurotopo/data/hub.py`), and `NOTICE`. Every local markdown anchor, all 188 external URLs, all 26 arXiv identifiers, and all 28 DOIs were checked live against arXiv, Crossref, and upstream hosts.

**Core scientific finding:** Every preregistered confirmatory verdict holds without exception:

| Hypothesis | Audited Verdict | Evidence |
|---|---|---|
| **H1-A** (fitted shape, primary) | `0/3` pass (weekdays, months, residues all open helices) | [`results/science/decisions.csv`](../../results/science/decisions.csv) |
| **H1-B** (persistent homology, primary) | `0/3` pass (weekdays fail 3D loop; months lack strict 3D $\theta_B$; residues pass 3D but lack strict 10D $\theta_B$) | [`results/science/decisions.csv`](../../results/science/decisions.csv) |
| **H2** (specificity controls) | Not falsified (`0/6` ordinal, `0/3` init, `0/20` smooth controls pass) | [`results/exp3/summary.json`](../../results/exp3/summary.json) |
| **H3** (days with times, day phase) | Fail (`A` and `B`; leading 3D loop dies inside one day cluster) | [`results/science/decisions.csv`](../../results/science/decisions.csv) |
| **H4** (classification & A/B agreement) | Balanced accuracy `0.50` (McNemar $p = 1.0$); full-vector agreement `27/44`, loop+void `31/44` | [`results/science/h4_datasets.csv`](../../results/science/h4_datasets.csv) |
| **H5** (synthetic benchmark, 30,114 eligible) | `P = 0.618`, `S = 0.659`, `Ba = 0.714`, `Bb = 0.812`, `Bc = 0.369`, `MC = 0.594` (subset `2,427` where `P = 0.615`); arc/sphere leads reverse under unrounded angular domains | [`results/science/benchmark.csv`](../../results/science/benchmark.csv) |
| **H6** (manifold steering) | **Untested / postponed** (offline and model stages unrun) | [`results/science/h6_datasets.csv`](../../results/science/h6_datasets.csv) |

While confirmatory outcomes are sound, the audit uncovered **8 core-library bugs, 1 broken external URL (HTTP 404), 8 exploratory/post hoc experiment bugs, critical LaTeX macro & build-hygiene defects, 16 visual/poster/UI defects, and multiple documentation/HF-card discrepancies**. All were fixed on CPU without removing any figure, animation, table, control, citation, or anchor (`scripts/check_content_preservation.py` passes cleanly).

---

## 2. Methodology

1. **Independence:** Conducted blind to `reports/reviews/*` until all primary code, data, figure, link, and paper findings were recorded.
2. **Zero GPU:** Every test, recomputation, and verification command ran on CPU with `CUDA_VISIBLE_DEVICES=""`.
3. **Live source & citation grounding:** Verified all 26 arXiv IDs against `export.arxiv.org`, all 28 DOIs against `api.crossref.org`, and all 188 distinct external URLs via HTTP requests. Every arXiv ID and DOI resolved cleanly; one broken URL (`https://joblib.readthedocs.io/en/stable/parallel.html` → HTTP 404) was identified in `src/neurotopo/experiments/exp1_batches.py` and fixed to `https://joblib.readthedocs.io/en/stable/generated/joblib.Parallel.html` (HTTP 200).
4. **Visual & UI audit:** Inspected all 22 PNG figures, all 4 GIFs, `docs/index.html`, `docs/examples.html`, `docs/worked_example.html`, `docs/scientific-audit.html`, and all 44 `docs/data/*.json` files directly.
5. **Selective CPU reruns (Deviation D16):** Reran only the exploratory, post hoc, and science-replay phases affected by code fixes (`exp4`, `exp0` dense check, `exp1outliers`, `exp1` rescore, `exp3`, `audit4`, `power2`, `audit`, `audit3`, `loops`, `voids`, `science-*`), preserving slow unchanged confirmatory phases (`exp1` raw persistence, `exp2`).

---

## 3. Confirmed findings and fixes

### 3.1 Core mathematical & library modules (PR #50)

| Module | Issue found | Fix applied |
|---|---|---|
| [`src/neurotopo/geometry/pca.py`](../../src/neurotopo/geometry/pca.py) | `kk = min(k, d)` crashed or failed to zero-pad when $D > 512$ and $N < k$ (e.g., `R5a_llama_weekdays_means` with $k = 10$). | Changed to `kk = min(k, evecs.shape[1])` so `basis` pads to `(d, k)` and `y` pads to `(n, k)`. |
| [`src/neurotopo/tda/invariants.py`](../../src/neurotopo/tda/invariants.py) | `mst_edges()` dropped coincident points in SciPy's sparse MST and crashed on coplanar 3D clouds ($N > 1000$) via `QhullError`; `betti_at_scale()` lacked bounds guard. | Deduplicate points with explicit zero-length MST edges, fall back to dense `pdist` on `QhullError`, and guard `k >= len(dgms)`. |
| [`src/neurotopo/tda/ground_truth.py`](../../src/neurotopo/tda/ground_truth.py) | `margin_ratio(margin, nu)` returned `+inf` for `margin <= 0` when `nu == 0` and mishandled `NaN`. | Return `nan` on `NaN`, `0.0` for `margin == 0.0`, and signed `±inf` when `nu <= 0`. |
| [`src/neurotopo/stats/circular.py`](../../src/neurotopo/stats/circular.py) | `wrap(-pi)` returned `-pi` instead of `+pi`; `concept_means` returned arbitrary angle `0` on antipodal cancellation; `max_over_frequency_pvalue` returned spurious `1/(mc+1)` on `NaN`; `cyclic_order_p(2)` returned `2.0 > 1.0`. | Enforced `(-pi, pi]`, masked non-finite inputs and `|z| <= 1e-12`, and clamped `cyclic_order_p(n <= 3)` to `1.0`. |
| [`src/neurotopo/tda/circular.py`](../../src/neurotopo/tda/circular.py) | Unstable re-sorting of `dgm1`, missing `cocycle_idx` bounds check, inconsistent return keys across branches, unhandled DREiMac refusal strings. | Indexed sorted `dgm1[cocycle_idx]` directly, unified return keys (`candidate_bar`, `cover_radius`, `uncovered`), and caught `"do not intersect"` / `"integral lift"`. |
| [`src/neurotopo/steering/loops.py`](../../src/neurotopo/steering/loops.py) & [`models.py`](../../src/neurotopo/steering/models.py) | Wrong `scale *` docstring; `NaN` and IEEE-754 `(-1e-17) % 2pi == 2pi` duplicate spline knots; `random_loop` assumed square `basis_k`; `models.py` device mismatch under CPU offload and missing `layer < 1` guard. | Fixed spline guards, non-square `basis_k` sampling, device placement on `hs`/`logits`/`p`, probability denominator clamping, and docstrings. |
| [`src/neurotopo/log.py`](../../src/neurotopo/log.py) & [`config.py`](../../src/neurotopo/config.py) | Unclosed `FileHandler`s leaked descriptors across phases; `config.load()` returned mutable cached dict. | Closed handlers before removal; returned `copy.deepcopy(...)`. |
| [`src/neurotopo/experiments/exp1_batches.py`](../../src/neurotopo/experiments/exp1_batches.py) | Dead HTTP 404 URL `joblib.readthedocs.io/en/stable/parallel.html`. | Updated to `generated/joblib.Parallel.html` (HTTP 200). |

### 3.2 Exploratory, post hoc & audit phases (PR #51, PR #52 — Deviation D16)

| Phase / File | Issue found | Fix & numerical effect |
|---|---|---|
| **Exp4** [`exp4_similarity.py`](../../src/neurotopo/experiments/exp4_similarity.py) | `significant_diagrams()` ignored `b0_minfrac = 0.02`, keeping singleton H0 outlier bars and turning `C3_llama_counting_init` into a fake `2.036` outlier. | Implemented Kruskal union-find `b0_minfrac` filter matching `b0_single_linkage`. `C3_llama_counting_init` now maps to `helix / line / gaussian blob`; cyclic cohesion shifts `p: 0.581 → 1.000` (`mean_within = 0.335`). |
| **Exp0 dense check** [`exp0_analytic.py`](../../src/neurotopo/experiments/exp0_analytic.py) | `pts[:2000]` slice on 10,000-point surfaces overestimated MST spacing $h$ by $\sqrt{5}$. | Computed spacing on full `pts`. Resolved checks increase `225/228 (0.9868) → 227/230 (0.9870)`, restoring 2 real spheres; overall `227/234 = 0.9701` (4 near-apex cone frusta with opening `0.0025–0.0033` + 3 tori). |
| **Exp1** [`exp1_synthetic.py`](../../src/neurotopo/experiments/exp1_synthetic.py) | `per_dim` included `polytope` in `b1`/`b2` despite H5 scoring polytope on `b0` only; `outlier_check()` resampled flag groups separately instead of jointly like `science/cohorts.py`. | Excluded `polytope` from `b1`/`b2` `per_dim` and used joint chunk resampling (`science/cohorts.interval_pair`). `outliers.json` and `false_positives.csv` 95% CIs are now identical (`[0.07124, 0.09766]`). |
| **Exp3** [`exp3_cyclic.py`](../../src/neurotopo/experiments/exp3_cyclic.py) | Multi-coordinate `a_pass` applied `min` p-value across coordinates unconditionally; exploratory BH shrunk denominator to 5 and omitted Exp4 cohesion. | Evaluated per-coordinate Holm p-values; recorded all 27 planned exploratory tests (`q_bh`, with unavailable tests at `p = 1.0` + Exp4 cohesion) alongside `q_bh_available`. |
| **Power2** [`power.py`](../../src/neurotopo/experiments/power.py) | `ring`, `arc300`, and `random` shared RNG seeds (correlating replicates at `0.998`); `k = 113` did not invoke `max_over_frequency_pvalue`; `run_v2()` skipped `env_record`. | Added arrangement index to RNG seed derivation, wired `max_over_frequency_pvalue` for `k = 113`, and recorded `results/power/env.json`. |
| **Exp7** [`exp7_audit.py`](../../src/neurotopo/experiments/exp7_audit.py) | Closure ratio median included closing step (`steps` instead of `steps[:-1]`); missing `concept_theta` for Grokking silently reported `constant_concepts = 0`. | Aligned median denominator to `steps[:-1]`; returned `concept_theta_present = False`, `constant_concepts = None`, `uncovered = 0`. |
| **Exp8** [`exp8_null_specificity.py`](../../src/neurotopo/experiments/exp8_null_specificity.py) | `false_loop` included `polytope` (violating H5) and pooled `sphere` with contractible targets; cluster `top3` matching pooled 2D/3D arrangements; `steps` median included closing step. | Excluded `polytope` from `false_loop` (`MC|subset` `0.183`, `n = 1,751`), added `false_loop_contractible` (`0.177`, `n = 1,540`) and `false_loop_all_b1_0` (`0.174`, `n = 1,982`), matched `top3` per arrangement, and used `steps[:-1]`. |
| **Exp9** [`exp9_independent_audit.py`](../../src/neurotopo/experiments/exp9_independent_audit.py) | Tested `0/20` only against nominal `0.05` instead of exact `m = 199` exchangeable rank rate `9/200 = 0.045`. | Reported `exact_rank_rate = 0.045` and `binom_p_vs_exact_rank = 1.0` alongside `binom_p_vs_005 = 1.0`. |
| **Loops & Voids** [`loop_search.py`](../../src/neurotopo/experiments/loop_search.py), [`void_search.py`](../../src/neurotopo/experiments/void_search.py) | Ignored `alignment.NO_CONCEPTS`, fabricating `"4 of 7 concepts"` on 5-point `C3_tms_dense` and 7 bins on binary `R9_llama_truth_cities`. | Set `n_concepts = 0` (`— (feature directions)`) on TMS clouds and `n_concepts = 2` on `R9_llama_truth_cities`; fixed `void_search.py` docstring. |
| **Science replay** [`science/synthesis.py`](../../src/neurotopo/science/synthesis.py) | Left `p_top10_rips` blank for all 20 `C1_*` clouds measured in Exp9; only asserted H1 certification for selected loops. | Joined `results/exp9_audit4/c1_top10.csv` (populating `34/44` clouds in `dataset_assessment.csv`), verified `dimension == 2` certification for all `10` selected voids, and recorded `results/science/env.json`. |

### 3.3 Before/after summary of affected exploratory & post hoc metrics

| Metric | Pre-D16 value | Post-D16 value | Cause |
|---|---|---|---|
| Exp4 cyclic-group cohesion exact $p$ | `0.581` | `1.000` (`mean_within = 0.335`) | Enforced `b0_minfrac = 0.02` in H0 diagram |
| Exp4 `C3_llama_counting_init` nearest template | `ring of 12` (fake `2.036` H0 outlier) | `helix / line / gaussian blob` | Enforced `b0_minfrac = 0.02` in H0 diagram |
| Exp0 dense-check resolved agreement ($\ge 4$ spacings) | `225/228` (`0.9868`) | `227/230` (`0.9870`) | Removed `pts[:2000]` surface spacing truncation |
| Exp1 `P` flagged outlier 95% CI (`outliers.json`) | `[0.0709, 0.0978]` (separate resampling) | `[0.07124, 0.09766]` (matches `false_positives.csv`) | Unified joint chunk bootstrap |
| Exp3 exploratory BH family size | `5` (measured only, no Exp4) | `27` planned (`6` available, both reported) | Full preregistered exploratory family |
| Power2 `k = 7` weekdays-like ring loop pass (`40` reps) | `0.150` (`6/40`, coupled RNG) | `0.175` (`7/40`, CI `[0.073, 0.328]`, interp `0.190`) | Independent per-arrangement RNG seeds |
| Power2 `k = 12` months-like ring loop pass (`40` reps) | `0.200` (`8/40`, coupled RNG) | `0.225` (`9/40`, CI `[0.108, 0.385]`, interp `0.187`) | Independent per-arrangement RNG seeds |
| Exp7 3D last-to-first / median step (weekdays, months, days_time, colours) | `1.88, 1.94, 1.71, 1.84` (all $n$ steps) | `1.972, 1.985, 1.730, 1.861` ($n-1$ steps) | Aligned with `stats/circular.py` `steps[:-1]` |
| Exp8 `MC\|subset` false-loop rate | `0.174` (`n = 1,982`, incl. polytope) | `0.183` (`n = 1,751`, excl. polytope); contractible `0.177` (`n = 1,540`) | Aligned with H5 polytope exclusion |
| `dataset_assessment.csv` rows with `p_top10_rips` | `14/44` | `34/44` | Joined `results/exp9_audit4/c1_top10.csv` |
| `loops`/`voids` `n_concepts` on TMS toy models | `7` (fabricated index bins) | `0` (`— (feature directions)`) | Explicit `alignment.NO_CONCEPTS` handling |

### 3.4 Report pipeline, paper, visuals, interactive UI & Hugging Face card (PR #53, PR #54)

- **LaTeX macros & manuscript:** Fixed duplicate `\NToyN` collision (`toy.n` vs. `toy.N`) and LaTeX special-character escaping in `numbers.py`; removed 7 stale Nov 22 build auxiliary files in `paper/`; added `Hypercurious Lab`, `burian.lib@gmail.com`, `6 December 2026`, `\citep{bhalla2026sae}`, `weak2024` 2026 CAMS publication details, bordered-surface genus formula ($\chi = 2 - 2g - n_\partial$), and `\label`/`\ref` cross-references across all figures and tables in `paper/main.template.tex`.
- **NeurIPS poster & figures:** Corrected `poster.py` `METHOD_B` (distinguishing registered nominal `p < 0.05` from post hoc BH `q < 0.05`) and formatted `39,000`/`30,114` with commas; fixed wording (`"when the shell forms (at birth)"`), legends, verdict-aligned bar colors, error bars (`fig_power`), label spacing (`fig_exp4`, `fig_void_gallery`, `fig_void_life`), `0.5%` subsample accuracy (`fig_detected_voids`), and inside-axes DTM trigger text (`fig_exp1_outliers`) across `figures.py`.
- **Interactive HTML explorer (`site.py`, `science.py`):** Replaced fixed `RMAX = 1.5` with per-cloud dynamic `rMax(d)` so `C3_llama_counting_init`'s `[4.40254, 4.54201]` bar is fully visible and selectable; initialized `rExact` on load so narrow top holes (`C1_gp_0`, `C1_gp_4`) open alive; made the top-loop black ring clickable; disabled/annotated unavailable `theta_B` option; colored `R2_grokking_WE` by `20r mod 113`; added cross-page navigation links (`scientific-audit.html`, `examples.html`, `worked_example.html`).
- **Documentation & Hugging Face card:** Fixed `README.template.md` `MC` subset denominator clarity, Method B nominal-vs-BH wording, and ten-PC draw count; fixed `docs/templates/worked_example.md` broken README anchor and stale verdict strings; fixed `docs/glossary.md` BH FDR definition and bordered-surface genus; added `real/extract_status.json` (52nd manifest file) and split bash/PowerShell commands in `docs/reproduce_inputs.md`; expanded `reports/experiments/` summaries; fixed `reports/deviations.md` P2 cone/torus margins; and updated `src/neurotopo/data/hub.py` to list all `results/` directories, template `hf.dataset` dynamically, add upstream dataset licences, and place the audit summary above `## Licences`.

---

## 4. Verification

All checks ran strictly on CPU (`CUDA_VISIBLE_DEVICES=""`) after rebuilding with `uv run --frozen python run.py report site pdf science-verify`:
- **Unit & regression tests:** `uv run --frozen pytest -q` (including 11 new regression tests for D16 fixes).
- **Content preservation:** `uv run --frozen python scripts/check_content_preservation.py` exits `0` with zero lost paths, figures, animations, citations, anchors, or records.
- **Publication verification:** `run.py science-verify` verifies PDF byte identity (`paper/main.pdf == reports/paper.pdf`), zero unresolved citations/references, unique LaTeX macros in `paper/generated/numbers.tex`, zero stale aux files in `paper/`, dynamic `rMax()` in `docs/index.html`, and exact parity of all 44 explorer JSONs and both tables in `docs/scientific-audit.html`.
- **Links & visual inspection:** Zero broken local links/anchors, zero HTTP 404 external URLs, and direct visual inspection of all modified figures.
