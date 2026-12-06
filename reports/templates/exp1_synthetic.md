# H5 synthetic instrument comparison

Date: 2026-11-15; audited 2026-11-26 (D15) and 2026-12-06 (D16: polytope excluded from per-dimension b1/b2 accuracy, joint chunk resampling harmonized in `outliers.json`). Code: `src/neurotopo/experiments/exp1_synthetic.py`, `src/neurotopo/science/benchmark.py`. Results: `results/exp1/`, `results/science/`.

The registered target is the source's catalog vector at exported parameters. Eligibility requires ρ_A ≥ 1 and polytopes are scored on components alone. The majority and predicted-family targets and fixed persistence thresholds are determined on validation. The fixed-target sensitivity uses identical predictions and eligible test clouds. A cluster-bootstrap resample draws whole source generator chunks. [Registration](preregistration.md) · [Estimator implementation](../src/neurotopo/experiments/exp1_synthetic.py) · [Independent target reconstruction](../src/neurotopo/science/benchmark.py)

## Data and estimators

The fixed test set contains {{exp0.test_clouds}} clouds from {{exp0.test_families}} families. The validation stream contains {{exp0.validation_clouds}} clouds. Sample size and noise vary across the generator cells. Of the test clouds, {{exp1.n}} meet the catalog margin cutoff. The learned family predictor has access to a training distribution built from these families. [Test targets](../results/exp0/synth_test_topology.csv.gz) · [Validation targets](../results/exp0/synth_val_topology.csv.gz) · [Scoring implementation](../src/neurotopo/experiments/exp1_synthetic.py)

| Estimator | Prediction rule |
|---|---|
| P, registered | Count alpha H1 and H2 intervals passing the empirical left-Gumbel score after correction within each diagram. Estimate components by cutting the minimum spanning tree at {{power.b0_tau:1}} times its median edge length and retaining sufficiently large components (minimum fraction {{power.b0_minfrac:2}}). |
| S, filtration variant (D1) | Use Rips H1 with the Rips score transform. Keep the alpha H2 and component estimates. |
| Ba, fixed thresholds | Count alpha H1 bars with ratio above {{power.pi0_1:1}} and H2 bars above {{power.pi0_2:1}}. Validation selects both cutoffs. |
| Bb and Bc, baselines | Bb looks up the modal target for the source fitter's predicted family. Bc predicts the modal vector among eligible validation clouds. |
| MC, matched subset | Compare observed ratios with the maxima from Gaussian clouds matched in sample size and 3D covariance. Compare P and MC on the same eligible examples. |

Alpha bars use radius units. A positive gap remains open in the analytical angular domain even if sampling makes the thickened gap hard to distinguish from closure. At finite sample size, score calibration also depends on the object, the noise and the sampling density. [Estimator code](../src/neurotopo/tda/estimators.py) · [Empirical score and calibration](../results/science/blob_score_strata.csv) · [Analytic control predictions](../results/science/analytic_controls.csv)

## Accuracy, calibration and paired differences

<!-- BEGIN:exp1 -->
<!-- END:exp1 -->

The registered P minus Ba difference is {{exp1.diff.Ba:3}} [{{exp1.diff.Ba.lo:3}}, {{exp1.diff.Ba.hi:3}}]. P minus Bb is {{exp1.diff.Bb:3}} [{{exp1.diff.Bb.lo:3}}, {{exp1.diff.Bb.hi:3}}]. P exceeds the majority comparator by {{exp1.diff.Bc:3}} [{{exp1.diff.Bc.lo:3}}, {{exp1.diff.Bc.hi:3}}]. The methods vary in access to generator-specific information, so the comparisons are in-distribution. [Result table](../results/exp1/summary.json)

The pinned generators report closed arcs and spheres at an angular fraction of 0.98. A positive gap remains for {{sci.arc.test}} test arcs ({{sci.arc.eligible}} eligible) and {{sci.sphere.test}} sphere-family objects ({{sci.sphere.eligible}} eligible) labeled closed. Changing only those targets reverses P versus Bb on both families. The conditional flagged-cloud false-positive rate is {{sci.fpr.all.flag.hits}}/{{sci.fpr.all.flag.n}} with all eligible contractible targets. Flag status measures distance to a sampled shape and can be affected by sample size or family. This false-positive rate leaves the registered distance-to-measure ablation untriggered. The audit reports separate blob calibration by noise and size and exact-domain controls at a specified radius. [Paired intervals](../results/science/benchmark.csv) · [False-positive analysis](../results/science/false_positives.csv) · [Calibration](../results/science/blobs.csv) · [Known-domain controls](../results/science/analytic_controls.csv)

![Comparison under catalog and unrounded angular labels](../docs/figures/fig_scientific_audit.png)

## Which changes affect performance?

![Estimator and baseline catalog accuracies and confidence intervals](../docs/figures/fig_exp1_estimators.png)

The family baseline has the highest registered catalog accuracy. On the smaller matched comparison, P minus MC is {{sci.p_vs_mc.P_minus_method:3}} (95% interval {{sci.p_vs_mc.difference_low:3}} to {{sci.p_vs_mc.difference_high:3}}). That interval includes zero. [Matched subset estimates](../results/science/mc_subset.csv)

![Catalog accuracy across margin-to-noise bins](../docs/figures/fig_exp1_by_rho.png)

At the post hoc cutoff ρ_A ≥ 4, {{exp1.well.n}} clouds from {{exp1.well.n_families}} families qualify. The two columns below score exactly the same predictions on the same rows. The first gives each represented family equal weight, as in H5. The second weights each cloud equally, as in the margin plot. Blobs, disks and paraboloids together supply {{exp1.well.trivial_frac_pct}}% of these clouds. The subset contains {{exp1.well.n_torus}} tori. [Per-cloud data](../results/exp1/per_cloud.csv.gz) · [Family counts, intervals and margin bins](../results/exp1/summary.json)

| Estimator | Equal-family accuracy (95% generator-chunk interval) | Equal-cloud accuracy |
|---|---:|---:|
| P, alpha persistence | {{exp1.well.P.acc:3}} [{{exp1.well.P.lo:3}}, {{exp1.well.P.hi:3}}] | {{exp1.rho4.P:3}} |
| S, Rips loop variant | {{exp1.well.S.acc:3}} [{{exp1.well.S.lo:3}}, {{exp1.well.S.hi:3}}] | {{exp1.rho4.S:3}} |
| Ba, fixed thresholds | {{exp1.well.Ba.acc:3}} [{{exp1.well.Ba.lo:3}}, {{exp1.well.Ba.hi:3}}] | {{exp1.rho4.Ba:3}} |
| Bb, predicted family | {{exp1.well.Bb.acc:3}} [{{exp1.well.Bb.lo:3}}, {{exp1.well.Bb.hi:3}}] | {{exp1.rho4.Bb:3}} |
| Bc, validation majority | {{exp1.well.Bc.acc:3}} [{{exp1.well.Bc.lo:3}}, {{exp1.well.Bc.hi:3}}] | {{exp1.rho4.Bc:3}} |

Bb leads P when families count equally. The paired P minus Bb difference is {{exp1.well.diff.Bb:3}} [{{exp1.well.diff.Bb.lo:3}}, {{exp1.well.diff.Bb.hi:3}}]. Against Ba the difference is {{exp1.well.diff.Ba:3}} [{{exp1.well.diff.Ba.lo:3}}, {{exp1.well.diff.Ba.hi:3}}]. P's point estimate is slightly higher than Bb's when clouds count equally. [Paired comparisons on the high-margin subset](../results/exp1/summary.json)

An additional diagnostic counts any detected loop even if the full vector is wrong. On eligible targets with catalog b₁ ≥ 1, P detects a loop in a fraction {{audit3.P.sens:3}}. On catalog b₁ = 0 it flags a fraction {{audit3.P.fpr:3}}. These rates use the catalog convention for closure. [Margin subsets](../results/exp1/summary.json) · [Detection, false loops and their intervals](exp8_audit3.md)

![False positives among proxy-flagged and unflagged eligible contractible targets](../docs/figures/fig_exp1_outliers.png)

For P the corrected flagged rate is {{sci.fpr.all.flag.rate:4}} (95% interval {{sci.fpr.all.flag.low:4}} to {{sci.fpr.all.flag.high:4}}). The corresponding unflagged rate is {{sci.fpr.all.unflag.rate:4}} (95% interval {{sci.fpr.all.unflag.low:4}} to {{sci.fpr.all.unflag.high:4}}). Both `results/science/false_positives.csv` and `results/exp1/outliers.json` (since D16) resample eligible generator chunks jointly across both flag groups, so the plotted error bars and audit table agree identically. [Paired interval implementation](../src/neurotopo/science/cohorts.py) · [Plotted intervals](../results/exp1/outliers.json) The earlier cohort omitted eligible open arcs and caps. The proxy uses distances to the generating shape, and a dependence on sampling density can affect both the flag and detection. [Strata and denominators](../results/science/false_positive_strata.csv) · [All-cohort and six-family estimates](../results/science/false_positives.csv)

## How the outlier flag depends on its cutoff

For each observed point, the proxy takes its Euclidean distance to the nearest point in the dense reference sample of its generating shape. A cloud is flagged when its maximum distance exceeds a multiple of its median distance. D7 specified the factor {{exp1.out.factor:0}} before computing these flags, after the main benchmark outcomes were available. The smaller and larger factors are post hoc sensitivity checks. In the table, a false positive means that an estimator reports a loop or a void on an eligible catalog target with vector (1, 0, 0). [Deviation D7](deviations.md) · [Implementation](../src/neurotopo/experiments/exp1_synthetic.py) · [Flag counts, rates and sensitivity](../results/exp1/outliers.json)

| Distance multiplier | Flagged eligible contractible clouds | P false-positive fraction | S false-positive fraction |
|---:|---:|---:|---:|
| 4 | {{exp1.out.factor4.n}} | {{exp1.out.factor4.P:4}} | {{exp1.out.factor4.S:4}} |
| {{exp1.out.factor:0}} | {{sci.fpr.all.flag.n}} | {{sci.fpr.all.flag.rate:4}} | {{exp1.out.S.outlier:4}} |
| 8 | {{exp1.out.factor8.n}} | {{exp1.out.factor8.P:4}} | {{exp1.out.factor8.S:4}} |

Only P enters the registered {{exp1.out.thr:2}} ablation trigger. S exceeds that value at the specified multiplier. In the same flagged group Ba, Bb and Bc have false-positive fractions {{exp1.out.Ba.outlier:4}}, {{exp1.out.Bb.outlier:4}} and {{exp1.out.Bc.outlier:4}}, respectively. [Comparator results](../results/exp1/outliers.json) · [Registered decision](preregistration.md)

The generator activates its replacement process with probability {{exp1.out.gen.prob:1}}. When active, it draws a replacement probability uniformly from zero to {{exp1.out.gen.fracmax:1}} for that cloud. Raw replacement masks were unavailable. The table compares observed flags and the expected probability of at least one replacement, over **all** test clouds in each size bin. Neither column measures whether a particular point was injected. [Pinned nuisance generator](https://github.com/BurnyCoder/shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability/blob/4c5f3b665381380c81af22827bb3959032dac417/src/neurogeom/data/nuisance.py#L72-L82) · [Size-bin calculations](../results/exp1/outliers.json)

| Points per cloud | Fraction proxy-flagged | Expected fraction with at least one replacement |
|---|---:|---:|
| {{exp1.out.bin0.range}} | {{exp1.out.bin0.flagged:3}} | {{exp1.out.bin0.expected:3}} |
| {{exp1.out.bin1.range}} | {{exp1.out.bin1.flagged:3}} | {{exp1.out.bin1.expected:3}} |
| {{exp1.out.bin2.range}} | {{exp1.out.bin2.flagged:3}} | {{exp1.out.bin2.expected:3}} |
| {{exp1.out.bin3.range}} | {{exp1.out.bin3.flagged:3}} | {{exp1.out.bin3.expected:3}} |
