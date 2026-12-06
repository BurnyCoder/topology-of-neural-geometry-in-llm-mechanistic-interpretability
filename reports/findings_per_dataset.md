# Findings per dataset

Date: 2026-11-26; updated 2026-12-06 (independent audit, D16). Code: `src/neurotopo/science/synthesis.py`, `src/neurotopo/report/build.py`. Results: `results/science/dataset_assessment.csv`.

Each row in the [dataset evidence table](../results/science/dataset_assessment.csv) identifies the design, sample size, fitted family, 3D loop and void ratios, reference ranks, multiplicity adjustments and subsampling retention. The table includes conditional Monte Carlo tail intervals and the higher-dimensional results where computed (34 of 44 datasets, combining Exp5 and Exp9 `C1_*` smooth-curve controls since D16). A blank higher-dimensional entry indicates missing measurement. Every dataset remains observational.

<!-- BEGIN:readme_roles -->
| role | sets | loop in top-3 PCs (MC null, p < 0.05) | A: resolvable fitted hole, goes around | B: loop, goes around (θ_B, 3D) | B + top-10 check (full H1-B rule) | goes around once, post hoc (3D) |
|---|---|---|---|---|---|---|
| test: cyclic, primary (H1) | weekdays, months, grokking_WE | 2/3 | 0/3 | 1/3 | 0/3 | 2/3 |
| test: cyclic, secondary (H3) | days_time | 1/1 | 0/1 | 0/1 | 0/1 | 0/1 |
| test: cyclic, exploratory | colors | 1/1 | 1/1 | 1/1 | 0/1 | 1/1 |
| negative control: ordinal concepts (H2) | gpt2_wpos, counting, pythia_counting, years, temperature, age | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 |
| control: random-init networks (H2) | C3_weekdays_init, C3_months_init, C3_grokking_WE_init | 1/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| control: random walks / Gaussian processes (H2) | 20 sets | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 |
<!-- END:readme_roles -->

The registered H1-A and H1-B conjunctions fail in all three primary datasets. An open helix can show azimuthal order. Weekday loop p = 0.094. Month loop p = 0.002, with no strict coordinate. Residues align in a frequency-reordered circle in 3D, then lack a strict top-ten coordinate. For days with times the leading path is localized to one cluster. Colours show hue alignment in 3D, with a related pattern in the RGB stimulus baseline. H2's false-positive rule is not triggered. [Fit and coordinate outcomes](../results/science/decisions.csv) · [Measured and refused coordinates](../results/exp3/method_b.json) · [Localisation](../results/exp7_audit/summary.json)

Full and partial A/B agreement differ for four datasets when estimated components are included. The entire vector pair and classification eligibility are listed for every dataset. Both H6 phases lack outcomes. [H4 table](../results/science/h4_datasets.csv) · [H6 register](../results/science/h6_datasets.csv) · [26 Nov 2026 audit](reviews/2026-11-26-scientific-audit.md) · [6 Dec 2026 independent audit](reviews/2026-12-06-independent-audit.md)

## Measured datasets

`Points` counts the sample size N. `Input dimensions` precedes PCA. The two `p` columns give nominal, design-matched Monte Carlo tail probabilities for the largest alpha death/birth ratio. The last two columns (`Loop BH q` and `Void BH q`) give the Benjamini–Hochberg (BH) adjustment across all 44 datasets, applied separately to loops and voids. The [full measurements](../results/science/dataset_assessment.csv) also report the upper reference quantiles, BH adjustments, subsample frequencies and separate ten-PC tests where available. Rows representing class means and rows representing individual prompts are different analysis units.

<!-- BEGIN:dataset_measurements -->
| Dataset | Points | Input dimensions | Fitted family | Null design | 3D loop p | 3D void p | Loop BH q | Void BH q |
|---|---|---|---|---|---|---|---|---|
| C1_gp_0 | 200 | 768 | helix | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_gp_1 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_gp_2 | 200 | 768 | helix | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_gp_3 | 200 | 768 | helix | gaussian | 1.000 | 0.955 | 1.000 | 1.000 |
| C1_gp_4 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_gp_5 | 200 | 768 | helix | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_gp_6 | 200 | 768 | helix | gaussian | 1.000 | 0.996 | 1.000 | 1.000 |
| C1_gp_7 | 200 | 768 | helix | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_gp_8 | 200 | 768 | helix | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_gp_9 | 200 | 768 | helix | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_0 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_1 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_2 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_3 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_4 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_5 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_6 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_7 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_8 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C1_walk_9 | 200 | 768 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| C3_gpt2_wpos_init | 1023 | 768 | blob | gaussian | 0.299 | 0.020 | 1.000 | 0.176 |
| C3_grokking_WE_init | 113 | 128 | blob | gaussian | 0.046 | 0.191 | 0.253 | 0.934 |
| C3_grokking_WE_memorised | 113 | 128 | blob | gaussian | 0.831 | 0.612 | 1.000 | 1.000 |
| C3_llama_counting_init | 150 | 4096 | clusters | gaussian | 0.881 | 1.000 | 1.000 | 1.000 |
| C3_llama_months_init | 144 | 4096 | clusters | cluster | 0.074 | 0.863 | 0.362 | 1.000 |
| C3_llama_weekdays_init | 49 | 4096 | polytope | cluster | 0.765 | 0.045 | 1.000 | 0.330 |
| C3_tms_dense | 5 | 3 | polytope | gaussian | 0.001 | 0.019 | 0.011 | 0.176 |
| R1_gpt2_wpos | 1023 | 768 | sphere | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| R2_grokking_WE | 113 | 128 | helix | gaussian | 0.001 | 0.990 | 0.011 | 1.000 |
| R3_tms_n20 | 20 | 3 | sphere | gaussian | 0.191 | 0.001 | 0.700 | 0.015 |
| R3_tms_n6 | 6 | 3 | polytope | gaussian | 0.087 | 0.001 | 0.376 | 0.015 |
| R3_tms_n8 | 8 | 3 | polytope | gaussian | 0.004 | 0.001 | 0.029 | 0.015 |
| R4_llama_counting | 150 | 4096 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| R4b_pythia_counting | 150 | 1024 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| R5a_llama_weekdays | 49 | 4096 | helix | cluster | 0.094 | 0.518 | 0.376 | 1.000 |
| R5a_llama_weekdays_means | 7 | 4096 | sphere | gaussian | 0.731 | 0.072 | 1.000 | 0.453 |
| R5b_llama_months | 144 | 4096 | helix | cluster | 0.002 | 0.743 | 0.018 | 1.000 |
| R5b_llama_months_means | 12 | 4096 | helix | gaussian | 0.001 | 0.152 | 0.011 | 0.836 |
| R5c_llama_days_time | 336 | 4096 | ringing | cluster | 0.013 | 0.268 | 0.082 | 1.000 |
| R6_llama_years | 199 | 4096 | cone | gaussian | 0.775 | 0.739 | 1.000 | 1.000 |
| R7_llama_colors | 900 | 4096 | cone | cluster | 0.001 | 0.480 | 0.011 | 1.000 |
| R8a_llama_temperature | 150 | 4096 | ringing | gaussian | 1.000 | 1.000 | 1.000 | 1.000 |
| R8b_llama_age | 99 | 4096 | clusters | gaussian | 0.449 | 1.000 | 1.000 | 1.000 |
| R9_llama_truth_cities | 1496 | 4096 | ringing | gaussian | 0.861 | 0.672 | 1.000 | 1.000 |
<!-- END:dataset_measurements -->

## Interpreting individual clouds

| Cloud | What explains the observation |
|---|---|
| Weekdays and weekday means | The leading prompt-cloud loop fills at 0.032, before two weekday groups touch at 0.192. The last-to-first step is 1.97 times the median step. A once-around fitted azimuth is also seen in 8 of 8 smooth-process helix fits. [Localisation](../results/exp7_audit/summary.json) · [Fitted coordinates](coords_check.md) |
| Months and month means | The registered coordinate is unavailable. Relaxed settings give 3D R = 0.72, winding 1, and ten-PC winding 0 on the prompt cloud. The December–January step is 1.98 times the median. On the fit, the second axial harmonic has R² = 0.83. A periodic harmonic assumes closure. [Relaxed coordinates](../results/exp3/posthoc_relaxed_range.json) · [Fit diagnostics](coords_check.md) |
| Days with times | H3 uses day of week. The leading loop dies at 0.045, below the first between-day contact radius 0.160. The relaxed 3D day coordinate has winding 0. Its selected Rips interval is disjoint from the leading alpha interval on the comparison scale. [Interval comparison](exp3_cyclic.md) |
| Modular residues and checkpoints | In the trained embedding, reordering residue *a* by 20 × *a* mod 113 gives R = 0.973 and winding -1 in 3D. A size-matched subsample retains a loop above threshold in a fraction 0.33. The initialization checkpoint has nominal loop p = 0.046 and BH q = 0.253. An earlier training checkpoint is a distinct control. [Coordinate measurements](../results/exp3/method_b.json) · [Stability and Fourier components](exp7_audit.md) |
| Colour hue | Strict 3D R = 0.949 and winding -1. The ten-PC alignment appears under the relaxed setting. The input RGB triples also give a hue-aligned loop. The largest-empty-radius colour pocket has void p = 0.865. [Stimuli](exp7_audit.md) · [Pocket selection](voids.md) |
| Counts, years, temperature, age and GPT-2 positions | Ordered concepts may follow an open coordinate. For count and temperature the fitted curve parameter has Spearman correlation 0.999 and -0.997 with value. GPT-2 positions are fitted by a catalog sphere, while the point-cloud void reference gives p = 1.000. [Fit coordinates](coords_check.md) · [Different projections](exp4_exp5.md) |
| City truth statements | The exploratory prediction was two components. The tuned single-linkage estimate is 1 and the characteristic-scale count is 1. Supervised separation of truth labels is a separate question. [Component results](../results/exp2/invariants.csv) |
| Toy networks, smooth curves and initialization | In toy superposition networks, shells enclose spaces between feature directions. The six-feature shell's ratio is 1.224. Random curves can also enclose exploratory pockets. The ten-PC smooth-curve comparison has 0 reference exceedances among 20 clouds. The control rows above preserve the individual results. [Void gallery](voids.md) · [Process controls](../results/exp9_audit4/c1_top10.csv) |
