# Exp4 (similarity) and Exp5 (robustness)

Date: 2026-11-15; updated 2026-11-22 (independent audit, D14: smooth-curve controls in the top-10 test, `exp9_independent_audit.py`) and 2026-12-06 (independent audit, D16: `b0_minfrac` consistency in Exp4; exact exchangeable rank rate in Exp9). Code: `src/neurotopo/experiments/exp4_similarity.py`, `exp5_robustness.py`, `exp9_independent_audit.py`. Results: `results/exp4/`, `results/exp5/`, `results/exp9_audit4/`.

## Exp4: topological similarity (exploratory)

**Method.** The distance between two clouds is the bottleneck distance between their diagrams of significant bars (H0 from the b0 cut enforcing the validation-tuned `b0_minfrac = 0.02` minimum component size, fixed in [D16](deviations.md); H1 and H2 under the design-matched null), summed over dimensions. It is computed for the 44 clouds and 8 ideal templates (circle, rings of 7 and 12 clusters, helix, sphere, torus, line, blob), followed by MDS, a dendrogram, the nearest template, and an exact cohesion test of the cyclic group against all 4-subsets of the 10 cyclic and ordinal sets.

**Result.**
- The cyclic group is not cohesive: mean within-group bottleneck distance 0.335, exact p = 1.000 across all 210 subsets (with `b0_minfrac = 0.02` enforced, spurious singleton H0 outlier bars such as `C3_llama_counting_init` disappear).
- Almost every cloud is nearest to the topologically trivial templates (helix / line / blob, tied). Only months is nearest a ring of clusters.
- Even colours, with π ≈ 5, is closest to the trivial templates. Its loop bar is short in absolute radius units, and the bottleneck distance works in absolute units.

![MDS and dendrogram](../docs/figures/fig_exp4.png)

**Caveat.** Keeping only significant bars gives up the bottleneck stability theorem ([Cohen-Steiner, Edelsbrunner & Harer 2007](https://doi.org/10.1007/s00454-006-1276-5)): a bar just above the threshold in one cloud and just below it in a nearly identical cloud changes the distance by about half its length. The distance is computed exactly with `gudhi.bottleneck_distance` (e = 0), GUDHI's CGAL-based implementation by F. Godi after [Efrat, Itai & Katz 2001](https://doi.org/10.1007/s00453-001-0016-8) ([GUDHI documentation](https://gudhi.inria.fr/python/latest/bottleneck_distance_user.html)), not GUDHI's separate Hera interface.

**Learning.** Bottleneck distance in absolute radius units is dominated by bar length, not by π. A scale-free variant, for example log-coordinates of bars, is listed in the to-do. This exploratory analysis is reported as uninformative.

## Exp5: robustness

- **Projection** (top Rips H1 π in 3D → top-5 → top-10 → full-dimensional cosine dissimilarity). The last value is not comparable with the others: 1 − cos is not a metric and is about angle²/2 for small angles, so its π is roughly the square of an angular-distance π ([math fact-check](reviews/math-fact-check.md)):
  - colours: 4.97 → 3.61 → 2.67 → 4.22;
  - residues: 2.31 → 1.63 → 1.16 → 1.31;
  - months: 1.57 → 1.21 → 1.13 → 1.24;
  - weekdays: 1.30 → 1.19 → 1.22 → 1.45.
- **Offset removal** (subtract the per-offset means of "k days from"): the months loop stays significant (p = 0.003); weekdays still show none (p = 0.391).
- **Monte Carlo seeds 1 and 2:**
  - months loop p = 0.001 and 0.001;
  - residues 0.001 and 0.001;
  - weekdays 0.116 and 0.122.
- **Noise-scale definition of Method A:** resolvable fits number 27 under the main definition, 41 with the median term only, and 24 with doubled coverage. The three cyclic helices stay unresolvable under all three.

- **Top-10-PC loop test with a design-matched Monte Carlo null** (post hoc, [D6](deviations.md); 199 draws; Rips π vs null 95th percentile; [`results/exp5/topk_null.csv`](../results/exp5/topk_null.csv)):
  - colours: 2.67 vs 1.61 (p = 0.005);
  - residues: 1.16 vs 1.32 (p = 1.000);
  - months: 1.13 vs 1.23 (p = 0.550);
  - weekdays: p = 0.945;
  - significant overall: R5c_llama_days_time, R4_llama_counting, R6_llama_years, R8a_llama_temperature, R8b_llama_age, R7_llama_colors.

  ![top-10 loop test](../docs/figures/fig_top10.png)

- **DTM filtration (preregistered conditional):** not required. P's false-positive rate on outlier clouds is 0.084, below the 0.10 threshold ([deviation D7](deviations.md); [exp1_synthetic.md](exp1_synthetic.md)).

**Interpretation.**
- Raw persistence ratios are not comparable across dimensions and sample sizes. The top-10 statement therefore rests on the matched null above, which was added post hoc.
- **In 10 dimensions, loops are not specific to cyclic concepts.** Years, age, counting and temperature have significant top-10 loops. Months and residues do not.
- **These ordinal loops are not a generic artefact of ordered curves** (independent audit, [D14](deviations.md); post hoc, with a decision rule committed before the run; [`results/exp9_audit4/summary.json`](../results/exp9_audit4/summary.json), [`c1_top10.csv`](../results/exp9_audit4/c1_top10.csv)). The same test on the 20 smooth-curve controls (10 Gaussian processes, 10 random walks in ℝ⁷⁶⁸, N = 200) finds 0 of 20 significant (exact 95% CI of the rate 0–0.17; one-sided binomial p = 1.00 vs nominal 0.05 and p = 1.00 vs the exact m = 199 exchangeable rank rate 0.045 = 9/200); their largest Rips ratio is 1.009, against null thresholds of 1.39–1.73. Pre-specified verdict: the PCA-artefact explanation is not supported by the smooth-curve controls. The PCA projections of such curves are open Lissajous-type curves ([Antognini & Sohl-Dickstein 2018](https://arxiv.org/abs/1806.08805): PC_k ∝ cos(kπt)), and PC1 is monotone along the curve, so the top-10 curve does not close. The ordinal loops therefore need structure the controls lack: periodic features of numbers ([Kantamneni & Tegmark 2025](https://arxiv.org/abs/2502.00873)), clusters (ages form clusters, Exp0), or noise around a smooth curve, which the controls do not have. This test cannot tell these apart.
- The post hoc traversal test shows that ordinal values do not wind around those loops. Only colours keep both a loop and a single winding in 10D, and the colour prompts' own RGB values already have that loop (audit D8, [exp7_audit.md](exp7_audit.md)).
- Months and residues show different loop or alignment results across projections. Frequency structure and overlapping PCA eigenvalues are possible explanations for instability. These observations do not isolate its cause. [Projection-specific measurements](../results/science/dataset_assessment.csv)
- None of the conclusions depends on the Monte Carlo seed or on the offset nuisance factor.
