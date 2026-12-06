# Exp2: persistent-homology invariants of the 44 real clouds (Method B)

Date: 2026-11-15; wording corrected 2026-11-22 (independent audit, D14) and 2026-12-06 (independent audit, D16). Code: `src/neurotopo/experiments/exp2_invariants.py`, `realdata.py`. Results: `results/exp2/`, with nulls cached in `results/nulls/`. Rules: [preregistration](preregistration.md) · [validation tuning](../results/power/val_tuning.json).

## Method

- **Alpha diagrams** (H0–H2, radius units) of each source-identical, RMS-normalised top-3 PCA cloud. The recomputed clouds match the source's stored points within the 1e-3 guard (`tests/test_pca.py` enforces 1e-4; largest measured coordinate deviation across all 44 clouds: 5.0e-06).
- **Significance:** the maximum persistence ratio π = death/birth ([Bobrowski & Skraba 2023](https://doi.org/10.1038/s41598-023-37842-2)) is compared with 999 draws of a design-matched null.
  - Cluster-centre null for prompt-template designs: weekdays, months, days_time, colours (concept = hue), and the random-init weekday and month controls.
  - Full-dimensional matched-covariance Gaussian for everything else.
  - Every null draw passes through the same top-3 PCA normalisation.
- **Descriptive extras:**
  - universal-null counts for alpha (A = ½) and Rips (A = 1);
  - b0 by the tuned single-linkage rule;
  - size-filtered components and reference-selected loops and voids alive at the characteristic radius r_c, plus their alternating sum and a descriptive Betti label. These filtered counts differ from the ordinary Betti numbers of the entire complex at that radius.
  - a genus candidate, conditional on a connected closed orientable surface;
  - stability: the fraction of 200 subsamples of 80% (source seeds) whose top π exceeds the full cloud's null threshold.

## Results

The full estimated vector agrees with the fitted catalog vector on 27/44 clouds. Restricting the comparison to H1 and H2 gives 31/44. B uses the tuned component estimator and counts bars across scales. The Betti summary at r_c describes a separate scale-specific quantity. The table below reports descriptive topology and retention frequencies over subsamples. [Full paired estimates](../results/science/h4_datasets.csv) · [Independent null replay](../results/science/null_replay.csv)

<!-- BEGIN:exp2 -->
| id | N | design | top_pi1 | null_q95_pi1 | p_top_loop | top_pi2 | null_q95_pi2 | p_top_void | b0_rc | b1_rc | b2_rc | chi_rc | genus_rc | betti_label_rc | b1_alpha_univ | b1_rips_univ | loop_freq | family | A_b1 | A_b2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1_gp_0 | 200 | gaussian | 1.000 | 1.931 | 1.000 | 1.000 | 1.205 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | helix | 0 | 0 |
| C1_gp_1 | 200 | gaussian | 1.159 | 1.948 | 1.000 | 1.009 | 1.245 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 2 | 0 | 0.000 | ringing | 0 | 0 |
| C1_gp_2 | 200 | gaussian | 1.088 | 1.923 | 1.000 | 1.011 | 1.236 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 2 | 0 | 0.000 | helix | 0 | 0 |
| C1_gp_3 | 200 | gaussian | 1.164 | 1.941 | 1.000 | 1.093 | 1.243 | 0.955 | 1 | 0 | 0 | 1 | - | acyclic | 3 | 0 | 0.000 | helix | 0 | 0 |
| C1_gp_4 | 200 | gaussian | 1.002 | 1.948 | 1.000 | 1.004 | 1.197 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 1 | 0 | 0.000 | ringing | 0 | 0 |
| C1_gp_5 | 200 | gaussian | 1.369 | 1.928 | 1.000 | 1.054 | 1.244 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 1 | 0 | 0.000 | helix | 0 | 0 |
| C1_gp_6 | 200 | gaussian | 1.133 | 1.955 | 1.000 | 1.064 | 1.239 | 0.996 | 1 | 0 | 0 | 1 | - | acyclic | 2 | 0 | 0.000 | helix | 0 | 0 |
| C1_gp_7 | 200 | gaussian | 1.046 | 1.938 | 1.000 | 1.047 | 1.234 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 3 | 0 | 0.000 | helix | 0 | 0 |
| C1_gp_8 | 200 | gaussian | 1.005 | 1.941 | 1.000 | 1.005 | 1.205 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 1 | 0 | 0.000 | helix | 0 | 0 |
| C1_gp_9 | 200 | gaussian | 1.020 | 1.924 | 1.000 | 1.001 | 1.216 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 2 | 0 | 0.000 | helix | 0 | 0 |
| C1_walk_0 | 200 | gaussian | 1.053 | 1.901 | 1.000 | 1.000 | 1.215 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C1_walk_1 | 200 | gaussian | 1.118 | 1.914 | 1.000 | 1.000 | 1.213 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C1_walk_2 | 200 | gaussian | 1.065 | 1.916 | 1.000 | 1.000 | 1.212 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C1_walk_3 | 200 | gaussian | 1.101 | 1.905 | 1.000 | 1.000 | 1.213 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C1_walk_4 | 200 | gaussian | 1.180 | 1.922 | 1.000 | 1.003 | 1.215 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C1_walk_5 | 200 | gaussian | 1.104 | 1.917 | 1.000 | 1.002 | 1.214 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C1_walk_6 | 200 | gaussian | 1.065 | 1.956 | 1.000 | 1.006 | 1.216 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C1_walk_7 | 200 | gaussian | 1.074 | 1.932 | 1.000 | 1.000 | 1.220 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C1_walk_8 | 200 | gaussian | 1.086 | 1.904 | 1.000 | 1.000 | 1.216 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C1_walk_9 | 200 | gaussian | 1.352 | 1.923 | 1.000 | 1.000 | 1.213 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| C3_gpt2_wpos_init | 1023 | gaussian | 2.028 | 2.169 | 0.299 | 1.437 | 1.397 | 0.020 | 1 | 0 | 1 | 2 | 0 | sphere-like | 0 | 0 | 0.060 | blob | 0 | 0 |
| C3_grokking_WE_init | 113 | gaussian | 1.841 | 1.830 | 0.046 | 1.149 | 1.192 | 0.191 | 2 | 1 | 0 | 1 | - | other (2,1,0) | 0 | 0 | 0.015 | blob | 0 | 0 |
| C3_grokking_WE_memorised | 113 | gaussian | 1.502 | 1.829 | 0.831 | 1.098 | 1.188 | 0.612 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.050 | blob | 0 | 0 |
| C3_llama_counting_init | 150 | gaussian | 1.536 | 1.871 | 0.881 | 1.033 | 1.208 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.005 | clusters | 0 | 0 |
| C3_llama_months_init | 144 | cluster | 1.430 | 1.463 | 0.074 | 1.013 | 1.058 | 0.863 | 4 | 0 | 0 | 4 | - | 4 components | 0 | 0 | 0.045 | clusters | 0 | 0 |
| C3_llama_weekdays_init | 49 | cluster | 1.114 | 1.277 | 0.765 | 1.030 | 1.029 | 0.045 | 17 | 0 | 1 | 18 | - | other (17,0,1) | 0 | 0 | 0.020 | polytope | 0 | 0 |
| C3_tms_dense | 5 | gaussian | 1.235 | 1.118 | 0.001 | 1.001 | 1.000 | 0.019 | 1 | 1 | 0 | 0 | - | circle-like | 0 | 0 | 0.410 | polytope | 0 | 0 |
| R1_gpt2_wpos | 1023 | gaussian | 1.217 | 2.163 | 1.000 | 1.025 | 1.393 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 2 | 1 | 0.000 | sphere | 0 | 1 |
| R2_grokking_WE | 113 | gaussian | 2.446 | 1.830 | 0.001 | 1.049 | 1.199 | 0.990 | 1 | 2 | 0 | -1 | - | other (1,2,0) | 0 | 0 | 0.260 | helix | 0 | 0 |
| R3_tms_n20 | 20 | gaussian | 1.339 | 1.437 | 0.191 | 1.470 | 1.062 | 0.001 | 1 | 0 | 1 | 2 | 0 | sphere-like | 0 | 0 | 0.350 | sphere | 0 | 0 |
| R3_tms_n6 | 6 | gaussian | 1.155 | 1.183 | 0.087 | 1.224 | 1.013 | 0.001 | 1 | 0 | 1 | 2 | 0 | sphere-like | 0 | 0 | 0.000 | polytope | 0 | 0 |
| R3_tms_n8 | 8 | gaussian | 1.409 | 1.244 | 0.004 | 1.176 | 1.021 | 0.001 | 1 | 0 | 1 | 2 | 0 | sphere-like | 0 | 1 | 0.735 | polytope | 0 | 0 |
| R4_llama_counting | 150 | gaussian | 1.285 | 1.888 | 1.000 | 1.018 | 1.192 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| R4b_pythia_counting | 150 | gaussian | 1.323 | 1.869 | 1.000 | 1.026 | 1.184 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| R5a_llama_weekdays | 49 | cluster | 1.324 | 1.356 | 0.094 | 1.006 | 1.054 | 0.518 | 5 | 0 | 0 | 5 | - | 5 components | 0 | 0 | 0.010 | helix | 0 | 0 |
| R5a_llama_weekdays_means | 7 | gaussian | 1.052 | 1.190 | 0.731 | 1.017 | 1.020 | 0.072 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.125 | sphere | 0 | 0 |
| R5b_llama_months | 144 | cluster | 1.717 | 1.443 | 0.002 | 1.019 | 1.059 | 0.743 | 1 | 1 | 0 | 0 | - | circle-like | 0 | 1 | 0.900 | helix | 0 | 0 |
| R5b_llama_months_means | 12 | gaussian | 1.712 | 1.334 | 0.001 | 1.025 | 1.040 | 0.152 | 1 | 1 | 0 | 0 | - | circle-like | 0 | 0 | 0.340 | helix | 0 | 0 |
| R5c_llama_days_time | 336 | cluster | 2.011 | 1.873 | 0.013 | 1.061 | 1.093 | 0.268 | 8 | 1 | 0 | 7 | - | other (8,1,0) | 0 | 0 | 0.030 | ringing | 0 | 0 |
| R6_llama_years | 199 | gaussian | 1.635 | 1.937 | 0.775 | 1.124 | 1.234 | 0.739 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.080 | cone | 1 | 0 |
| R7_llama_colors | 900 | cluster | 5.025 | 2.379 | 0.001 | 1.244 | 1.346 | 0.480 | 1 | 1 | 0 | 0 | - | circle-like | 0 | 1 | 1.000 | cone | 1 | 0 |
| R8a_llama_temperature | 150 | gaussian | 1.334 | 1.889 | 1.000 | 1.020 | 1.190 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.000 | ringing | 0 | 0 |
| R8b_llama_age | 99 | gaussian | 1.580 | 1.792 | 0.449 | 1.001 | 1.166 | 1.000 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.045 | clusters | 0 | 0 |
| R9_llama_truth_cities | 1496 | gaussian | 1.931 | 2.202 | 0.861 | 1.287 | 1.411 | 0.672 | 1 | 0 | 0 | 1 | - | acyclic | 0 | 0 | 0.030 | ringing | 0 | 0 |
<!-- END:exp2 -->

The fitted Gaussian or cluster-centre reference preserves specified covariance or residual structure. It can reject open curves or caps. All projection and seed results concern this fixed corpus. Conditional Monte Carlo intervals and nested design-specific calibration are recorded in the audit. [Dataset evidence](../results/science/dataset_assessment.csv) · [Calibration](../results/science/calibration.csv) · [Independent scientific audit](reviews/2026-11-26-scientific-audit.md)

## Where the features occur

![Observed projections and their alpha persistence-ratio strip plots](../docs/figures/fig_real_gallery.png)

![Leading loop statistics against fitted null draws](../docs/figures/fig_null_tests.png)

The upper-tail result depends on the sampling design. For weekdays the leading loop dies at 0.032, before any two weekday groups touch at 0.192. For days with times the corresponding radii are 0.045 and 0.160. A loop inside one group can exceed a null threshold while carrying no ordering of the groups. The nominal loop test flags 8 of 44 clouds. After the post hoc Benjamini–Hochberg (BH) adjustment across those datasets, 6 have q < 0.05. [Observed ratios and adjusted ranks](../results/exp2/invariants.csv) · [Localisation](exp7_audit.md)

In the GPT-2 position cloud, a sphere fit assigns a catalog void. The leading observed void has ratio 1.02 against reference quantile 1.39. In the city-statement cloud, the tuned component estimate is 1, while the prediction specified two. Among the superposition models, the six-feature toy network has an octahedron-like shell with void ratio 1.224. These comparisons show why the target of an inference matters: a fitted surface, the offset of sampled points and a mechanism require different evidence. [Fitted catalog](exp0_analytic.md) · [City and control rows](findings_per_dataset.md) · [Measured shells](voids.md)

The nominal void comparison flags 6 clouds. Applying BH to the separate set of 44 void tests retains 3, all superposition networks with 6, 8 or 20 features. The initialization controls for GPT-2 positions and Llama weekdays, and the dense-feature control, fall below 0.05 only before adjustment. The dense-feature control still passes the adjusted *loop* test. Among the 14 R-series exports outside the toy networks, 0 have even a nominal void p < 0.05. Some of these exports derive from the same model. [Nominal and adjusted probabilities for every cloud](findings_per_dataset.md) · [Raw tests](../results/exp2/invariants.csv)

A full-cloud detection can be sensitive to removing points. In the 80% subsamples the leading void exceeds its full-cloud reference in fractions 0.765, 0.690 and 0.000 for the 20-, 8- and 6-feature networks, respectively. Removing even one of six vertices changes the octahedron-like shell. The frequency counts threshold exceedances and does not track the identity of a particular void. [Subsample results](../results/exp2/invariants.csv) · [Shell geometry](voids.md)

The size-matched subsampling check retains the leading-loop threshold in fractions 1.00 for colours, 0.93 for months and 0.33 for residues. These are frequencies under resampling the observed points. Gaussian reference tests can reject smooth caps or sheets, and recomputing the PCA basis can change the selected class. [Stability and eigenvalue gaps](exp7_audit.md) · [Null specificity simulations](exp8_audit3.md)
