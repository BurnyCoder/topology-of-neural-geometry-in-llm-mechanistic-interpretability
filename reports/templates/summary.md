# Summary of the neural geometry study

**Libor “Burny” Burian · Hypercurious Lab · scientific results audited 26 November & 6 December 2026**

Weekdays, months and modular residues all fail the complete registered observational test by both methods. In three PCs the months have a significant alpha loop, and residues also align and wind once in a strict Rips coordinate. Months lack a usable registered coordinate and residues lose theirs in ten PCs. Hue has a 3D alignment in both activation and input RGB data. These are observational results in specific projections. The amended primary H6 steering experiment is untested. [Conditions and Holm adjustments](../results/science/decisions.csv) · [RGB control](../results/exp7_audit/summary.json) · [Steering readouts](../results/science/h6_datasets.csv)

H2's specificity falsification rule was not triggered. H3's day-phase conjunction failed. H4 full-vector agreement is {{sci.h4_full}}/{{sci.n_real}}. Agreement restricted to loops and voids is {{sci.h4_partial}}/{{sci.n_real}}. All three classifiers attain balanced accuracy {{exp3.H4.conj_B:2}} on the designated labeled sets. [H1–H4 reconstruction](../results/science/hypotheses.json) · [Paired vectors](../results/science/h4_datasets.csv)

For H5 the registered catalog macro accuracies are {{exp1.P.acc:3}} for the alpha persistence estimator, {{exp1.Ba.acc:3}} for the tuned-threshold baseline and {{exp1.Bb.acc:3}} for the fitted-family baseline. The catalog calls near-complete arcs and caps closed. Using the true angular domains reverses the relative ranking of P and the family baseline in both families, with the original predictions and eligible rows. The flagged-cloud false-positive count is {{sci.fpr.all.flag.hits}}/{{sci.fpr.all.flag.n}}. The registered ablation trigger remains unmet. [Scores and paired intervals](../results/science/benchmark.csv) · [Flagged and unflagged denominators](../results/science/false_positives.csv)

Within the exploratory high-margin subset, the fitter leads persistence when each family counts equally. Persistence has the slightly higher point estimate when each cloud counts equally. In the observed corpus, {{exp2.n_void}} leading voids pass a nominal 3D test and {{exp2.n_void_q05}} pass the across-dataset BH adjustment, all in toy superposition networks. [Weighting and paired intervals](exp1_synthetic.md) · [Nominal and adjusted per-dataset results](findings_per_dataset.md)

The fresh Monte Carlo replay reproduces every reference rank. The chain audit finds {{sci.rep1.failed}} shortest birth paths that survive their paired death. Every selected gallery loop and every displayed shell passes the boundary check. The explorer identifies uncertified paths. [Certificates](../results/science/representatives.csv.gz) · [26 Nov 2026 audit](reviews/2026-11-26-scientific-audit.md) · [6 Dec 2026 independent audit](reviews/2026-12-06-independent-audit.md) · [Paper](../paper/main.pdf) · [Dataset-by-dataset findings](findings_per_dataset.md)

## Experiments overview

| Experiment | Observation or comparison | What it contributes |
|---|---|---|
| Fitted topology and coordinates | Apply the catalog rules to fitted parameters and find where labelled points fall on each fit. | All three primary fits are open helices. {{exp0.gp_wind1}} of {{exp0.gp_helix_n}} smooth-process controls fitted as helices also wind once around their fitted axes. [Catalog fits](exp0_analytic.md) · [Coordinate analysis](coords_check.md) |
| Validation and power | Tune component and persistence thresholds on validation. Simulate rings, open arcs and random centres. | In the corrected, post hoc simulated ring cell closest to the weekday variance share, the loop-test pass rate is {{audit.power.k7.ring.nearest_loop:2}}. Its exact interval is {{audit.power.k7.ring.ci_lo:2}} to {{audit.power.k7.ring.ci_hi:2}}. [Validation settings](../results/power/val_tuning.json) · [Simulation cells](../results/power/power_v2_summary.csv) |
| Exp1, synthetic instrument | Compare alpha and Rips estimators, fixed thresholds, fitted-family labels, a majority prediction and a smaller Gaussian-comparator cohort. | Accuracy depends on the target convention and the sampled families. [Calibration, false positives and paired comparisons](exp1_synthetic.md) |
| Exp2–3, observed clouds | Measure persistence relative to a design-matched reference, then test alignment and winding of available coordinates. | The month result depends on the coordinate setting. The residue result depends on projection dimension. A within-day loop can pass the reference while failing semantic traversal. [Invariants](exp2_invariants.md) · [Traversal](exp3_cyclic.md) |
| Exp4–5, similarity and robustness | Compare thresholded persistence diagrams, projection dimensions, prompt offsets, seeds and subsamples. | The cyclic-group cohesion test gives p = {{exp4.cohesion_p:3}}. Loop detection and angular alignment answer different questions in ten PCs. [Similarity and robustness](exp4_exp5.md) |
| Exp6, steering | Read out an offline decoder along candidate paths, then test paths in the model against registered controls. | Both stages await measurements. [Design and checkpoint controls](exp6_steering.md) |
| Exp7–9, post hoc diagnostics | Check the RGB stimuli, within-cluster localisation, spectral gaps, hole-free generative alternatives and smooth-control projections. | These quantify confounders and finite-design sensitivity. [Localisation and stimuli](exp7_audit.md) · [Null specificity](exp8_audit3.md) · [Ten-PC controls](../results/exp9_audit4/c1_top10.csv) |
| Worked example and galleries | Track paths and triangle shells through their birth and death radii. | The example illustrates the calculation on known points. The galleries document the exploratory selection rules and the audit checks each representative. [Worked example](../docs/worked_example.md) · [Loops](loops.md) · [Voids](voids.md) |

## Datasets (from the source project)

| Source observations | What one point represents |
|---|---|
| Llama-3.1-8B weekdays and months | The residual state at the named weekday or month (hidden-state index 5). Different offsets in the calendar prompt give repeated observations per label. The class-mean exports collapse these repetitions. |
| Llama-3.1-8B days with times, hues, years, temperatures and ages | The state at the last prompt token (index 19). The hue stimuli contain hex codes sampled at several saturations and lightness values. |
| Llama-3.1-8B city statements | A last-token state at index 12 for a labelled true or false statement. The component prediction is exploratory. |
| Llama-3.1-8B and Pythia-410m counting | A mean state for a given character count since the last newline, at hidden-state index 5 or 6 respectively. |
| GPT-2 positions and modular addition | One row of the GPT-2 positional matrix, or one residue embedding of the one-layer modular-addition model. The latter also has initialization and earlier-checkpoint controls. |
| Superposition models | A represented feature direction in a small learned weight matrix. A dense-feature control is provided. |
| Smooth-process and initialization controls | A point along a Gaussian process or random walk, or the corresponding observation in an initialized network. These give distinct baselines for projection effects and training. |

The [per-dataset guide](findings_per_dataset.md) gives the measured sample size, input dimension, fitted family and nominal and BH-adjusted 3D loop and void tests for every export. The source [extraction code and fit metadata](https://github.com/BurnyCoder/shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability/tree/4c5f3b665381380c81af22827bb3959032dac417/src/neurogeom/realdata) define the measurement unit and layer. The [glossary](../docs/glossary.md) illustrates components, loops, voids, persistence and winding. The [experiment notes](experiments/experiments.md) track how the analyses changed.
