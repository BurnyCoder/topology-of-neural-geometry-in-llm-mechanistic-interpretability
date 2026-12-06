# H5 synthetic instrument comparison

Date: 2026-11-15; audited 2026-11-26 (D15) and 2026-12-06 (D16: polytope excluded from per-dimension b1/b2 accuracy, joint chunk resampling harmonized in `outliers.json`). Code: `src/neurotopo/experiments/exp1_synthetic.py`, `src/neurotopo/science/benchmark.py`. Results: `results/exp1/`, `results/science/`.

The registered target is the source's catalog vector at exported parameters. Eligibility requires ρ_A ≥ 1 and polytopes are scored on components alone. The majority and predicted-family targets and fixed persistence thresholds are determined on validation. The fixed-target sensitivity uses identical predictions and eligible test clouds. A cluster-bootstrap resample draws whole source generator chunks. [Registration](preregistration.md) · [Estimator implementation](../src/neurotopo/experiments/exp1_synthetic.py) · [Independent target reconstruction](../src/neurotopo/science/benchmark.py)

## Data and estimators

The fixed test set contains 39000 clouds from 13 families. The validation stream contains 1560 clouds. Sample size and noise vary across the generator cells. Of the test clouds, 30114 meet the catalog margin cutoff. The learned family predictor has access to a training distribution built from these families. [Test targets](../results/exp0/synth_test_topology.csv.gz) · [Validation targets](../results/exp0/synth_val_topology.csv.gz) · [Scoring implementation](../src/neurotopo/experiments/exp1_synthetic.py)

| Estimator | Prediction rule |
|---|---|
| P, registered | Count alpha H1 and H2 intervals passing the empirical left-Gumbel score after correction within each diagram. Estimate components by cutting the minimum spanning tree at 12.0 times its median edge length and retaining sufficiently large components (minimum fraction 0.02). |
| S, filtration variant (D1) | Use Rips H1 with the Rips score transform. Keep the alpha H2 and component estimates. |
| Ba, fixed thresholds | Count alpha H1 bars with ratio above 3.0 and H2 bars above 1.4. Validation selects both cutoffs. |
| Bb and Bc, baselines | Bb looks up the modal target for the source fitter's predicted family. Bc predicts the modal vector among eligible validation clouds. |
| MC, matched subset | Compare observed ratios with the maxima from Gaussian clouds matched in sample size and 3D covariance. Compare P and MC on the same eligible examples. |

Alpha bars use radius units. A positive gap remains open in the analytical angular domain even if sampling makes the thickened gap hard to distinguish from closure. At finite sample size, score calibration also depends on the object, the noise and the sampling density. [Estimator code](../src/neurotopo/tda/estimators.py) · [Empirical score and calibration](../results/science/blob_score_strata.csv) · [Analytic control predictions](../results/science/analytic_controls.csv)

## Accuracy, calibration and paired differences

<!-- BEGIN:exp1 -->
| estimator | macro exact accuracy | 95% CI | n clouds |
|---|---|---|---|
| P_alpha_universal | 0.618 | [0.610, 0.626] | 30114 |
| S_rips_universal | 0.660 | [0.651, 0.670] | 30114 |
| Ba_fixed_pi | 0.714 | [0.703, 0.725] | 30114 |
| Bb_family_implied | 0.812 | [0.807, 0.816] | 30114 |
| Bc_majority | 0.555 | [0.553, 0.557] | 30114 |
| MC_gaussian3d (subset) | 0.594 | [0.561, 0.629] | 2427 |
| P_alpha_universal (subset) | 0.615 | [0.588, 0.644] | 2427 |
| S_rips_universal (subset) | 0.674 | [0.640, 0.703] | 2427 |

Paired differences (primary minus comparator):

| comparison | difference | 95% CI |
|---|---|---|
| P - S_rips_universal | -0.042 | [-0.051, -0.033] |
| P - Ba_fixed_pi | -0.096 | [-0.108, -0.084] |
| P - Bb_family_implied | -0.194 | [-0.203, -0.185] |
| P - Bc_majority | 0.063 | [0.055, 0.071] |

False-positive rate (b1 >= 1 or b2 >= 1) on resolvable contractible clouds, by N-bin:

| estimator | N-bin 0 | N-bin 1 | N-bin 2 | N-bin 3 |
|---|---|---|---|---|
| P_alpha_universal | 0.018 | 0.045 | 0.075 | 0.065 |
| S_rips_universal | 0.002 | 0.055 | 0.107 | 0.108 |
| Ba_fixed_pi | 0.000 | 0.002 | 0.029 | 0.076 |
| Bb_family_implied | 0.108 | 0.024 | 0.005 | 0.003 |
| Bc_majority | 0.000 | 0.000 | 0.000 | 0.000 |

Empirical-score calibration on blobs. FWER is the fraction with any flagged alpha H1 bar. The pooled Kolmogorov–Smirnov distance describes the bar scores within each size bin.

| N-bin | FWER | pooled KS D | bars | clouds |
|---|---|---|---|---|
| 0 | 0.009 | 0.117 | 3011 | 750 |
| 1 | 0.004 | 0.066 | 34043 | 750 |
| 2 | 0.000 | 0.048 | 185130 | 750 |
| 3 | 0.000 | 0.035 | 1003790 | 750 |

Blob false positives by sample size and noise, with generator-chunk intervals.

| N-bin | noise bin | flagged | clouds | rate | 95% CI |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 250 | 0.004 | [0.000, 0.012] |
| 0 | 1 | 2 | 250 | 0.008 | [0.000, 0.020] |
| 0 | 2 | 4 | 250 | 0.016 | [0.000, 0.036] |
| 1 | 0 | 1 | 250 | 0.004 | [0.000, 0.012] |
| 1 | 1 | 1 | 250 | 0.004 | [0.000, 0.012] |
| 1 | 2 | 1 | 250 | 0.004 | [0.000, 0.012] |
| 2 | 0 | 0 | 250 | 0.000 | [0.000, 0.000] |
| 2 | 1 | 0 | 250 | 0.000 | [0.000, 0.000] |
| 2 | 2 | 0 | 250 | 0.000 | [0.000, 0.000] |
| 3 | 0 | 0 | 250 | 0.000 | [0.000, 0.000] |
| 3 | 1 | 0 | 250 | 0.000 | [0.000, 0.000] |
| 3 | 2 | 0 | 250 | 0.000 | [0.000, 0.000] |

Per-family exact accuracy (resolvable clouds):

| family | P_alpha_universal | S_rips_universal | Ba_fixed_pi | Bb_family_implied | Bc_majority |
|---|---|---|---|---|---|
| arc | 0.651 | 0.753 | 0.788 | 0.576 | 0.582 |
| blob | 0.990 | 0.986 | 0.998 | 0.945 | 1.000 |
| clusters | 0.340 | 0.339 | 0.341 | 0.328 | 0.000 |
| cone | 0.007 | 0.334 | 0.534 | 0.943 | 0.000 |
| disc | 0.974 | 0.963 | 0.985 | 0.954 | 1.000 |
| ellipse | 0.257 | 0.546 | 0.509 | 0.990 | 0.000 |
| helix | 0.783 | 0.654 | 0.861 | 0.987 | 1.000 |
| line | 0.953 | 0.952 | 0.963 | 0.991 | 1.000 |
| paraboloid | 0.968 | 0.956 | 0.984 | 0.911 | 1.000 |
| polytope | 0.500 | 0.500 | 0.500 | 0.351 | 0.000 |
| ringing | 0.928 | 0.927 | 0.947 | 0.970 | 1.000 |
| sphere | 0.687 | 0.675 | 0.761 | 0.609 | 0.638 |
| torus | 0.000 | 0.000 | 0.111 | 1.000 | 0.000 |

Resolvable fraction of test clouds: 0.772.
<!-- END:exp1 -->

The registered P minus Ba difference is -0.096 [-0.108, -0.084]. P minus Bb is -0.194 [-0.203, -0.185]. P exceeds the majority comparator by 0.063 [0.055, 0.071]. The methods vary in access to generator-specific information, so the comparisons are in-distribution. [Result table](../results/exp1/summary.json)

The pinned generators report closed arcs and spheres at an angular fraction of 0.98. A positive gap remains for 1236 test arcs (1042 eligible) and 979 sphere-family objects (767 eligible) labeled closed. Changing only those targets reverses P versus Bb on both families. The conditional flagged-cloud false-positive rate is 350/4144 with all eligible contractible targets. Flag status measures distance to a sampled shape and can be affected by sample size or family. This false-positive rate leaves the registered distance-to-measure ablation untriggered. The audit reports separate blob calibration by noise and size and exact-domain controls at a specified radius. [Paired intervals](../results/science/benchmark.csv) · [False-positive analysis](../results/science/false_positives.csv) · [Calibration](../results/science/blobs.csv) · [Known-domain controls](../results/science/analytic_controls.csv)

![Comparison under catalog and unrounded angular labels](../docs/figures/fig_scientific_audit.png)

## Which changes affect performance?

![Estimator and baseline catalog accuracies and confidence intervals](../docs/figures/fig_exp1_estimators.png)

The family baseline has the highest registered catalog accuracy. On the smaller matched comparison, P minus MC is 0.021 (95% interval -0.021 to 0.060). That interval includes zero. [Matched subset estimates](../results/science/mc_subset.csv)

![Catalog accuracy across margin-to-noise bins](../docs/figures/fig_exp1_by_rho.png)

At the post hoc cutoff ρ_A ≥ 4, 18454 clouds from 12 families qualify. The two columns below score exactly the same predictions on the same rows. The first gives each represented family equal weight, as in H5. The second weights each cloud equally, as in the margin plot. Blobs, disks and paraboloids together supply 49% of these clouds. The subset contains 0 tori. [Per-cloud data](../results/exp1/per_cloud.csv.gz) · [Family counts, intervals and margin bins](../results/exp1/summary.json)

| Estimator | Equal-family accuracy (95% generator-chunk interval) | Equal-cloud accuracy |
|---|---:|---:|
| P, alpha persistence | 0.751 [0.739, 0.763] | 0.868 |
| S, Rips loop variant | 0.852 [0.838, 0.866] | 0.901 |
| Ba, fixed thresholds | 0.923 [0.915, 0.931] | 0.938 |
| Bb, predicted family | 0.820 [0.812, 0.829] | 0.859 |
| Bc, validation majority | 0.600 [0.595, 0.605] | 0.789 |

Bb leads P when families count equally. The paired P minus Bb difference is -0.070 [-0.084, -0.056]. Against Ba the difference is -0.172 [-0.184, -0.160]. P's point estimate is slightly higher than Bb's when clouds count equally. [Paired comparisons on the high-margin subset](../results/exp1/summary.json)

An additional diagnostic counts any detected loop even if the full vector is wrong. On eligible targets with catalog b₁ ≥ 1, P detects a loop in a fraction 0.162. On catalog b₁ = 0 it flags a fraction 0.018. These rates use the catalog convention for closure. [Margin subsets](../results/exp1/summary.json) · [Detection, false loops and their intervals](exp8_audit3.md)

![False positives among proxy-flagged and unflagged eligible contractible targets](../docs/figures/fig_exp1_outliers.png)

For P the corrected flagged rate is 0.0845 (95% interval 0.0712 to 0.0977). The corresponding unflagged rate is 0.0445 (95% interval 0.0383 to 0.0511). Both `results/science/false_positives.csv` and `results/exp1/outliers.json` (since D16) resample eligible generator chunks jointly across both flag groups, so the plotted error bars and audit table agree identically. [Paired interval implementation](../src/neurotopo/science/cohorts.py) · [Plotted intervals](../results/exp1/outliers.json) The earlier cohort omitted eligible open arcs and caps. The proxy uses distances to the generating shape, and a dependence on sampling density can affect both the flag and detection. [Strata and denominators](../results/science/false_positive_strata.csv) · [All-cohort and six-family estimates](../results/science/false_positives.csv)

## How the outlier flag depends on its cutoff

For each observed point, the proxy takes its Euclidean distance to the nearest point in the dense reference sample of its generating shape. A cloud is flagged when its maximum distance exceeds a multiple of its median distance. D7 specified the factor 6 before computing these flags, after the main benchmark outcomes were available. The smaller and larger factors are post hoc sensitivity checks. In the table, a false positive means that an estimator reports a loop or a void on an eligible catalog target with vector (1, 0, 0). [Deviation D7](deviations.md) · [Implementation](../src/neurotopo/experiments/exp1_synthetic.py) · [Flag counts, rates and sensitivity](../results/exp1/outliers.json)

| Distance multiplier | Flagged eligible contractible clouds | P false-positive fraction | S false-positive fraction |
|---:|---:|---:|---:|
| 4 | 5565 | 0.0672 | 0.0866 |
| 6 | 4144 | 0.0845 | 0.1081 |
| 8 | 3563 | 0.0932 | 0.1179 |

Only P enters the registered 0.10 ablation trigger. S exceeds that value at the specified multiplier. In the same flagged group Ba, Bb and Bc have false-positive fractions 0.0319, 0.0154 and 0.0000, respectively. [Comparator results](../results/exp1/outliers.json) · [Registered decision](preregistration.md)

The generator activates its replacement process with probability 0.3. When active, it draws a replacement probability uniformly from zero to 0.1 for that cloud. Raw replacement masks were unavailable. The table compares observed flags and the expected probability of at least one replacement, over **all** test clouds in each size bin. Neither column measures whether a particular point was injected. [Pinned nuisance generator](https://github.com/BurnyCoder/shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability/blob/4c5f3b665381380c81af22827bb3959032dac417/src/neurogeom/data/nuisance.py#L72-L82) · [Size-bin calculations](../results/exp1/outliers.json)

| Points per cloud | Fraction proxy-flagged | Expected fraction with at least one replacement |
|---|---:|---:|
| 5–12 | 0.047 | 0.095 |
| 13–64 | 0.147 | 0.202 |
| 65–254 | 0.257 | 0.275 |
| 257–1020 | 0.320 | 0.294 |
