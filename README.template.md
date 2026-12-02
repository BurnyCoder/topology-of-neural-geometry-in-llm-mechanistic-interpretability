# Topology of neural geometry

<a id="at-a-glance"></a>

**What it is.** A topological analysis of point clouds from the sibling **shape-fitting** project, whose fitter chooses among {{exp0.test_families}} geometric shape families. Its main view of each cloud is the **top three principal components (PCs)**, the directions that capture the most variation in the points. For weekdays, one point is Llama-3.1-8B’s residual stream at the weekday token in one prompt. “Two days from Monday” and “five days from Monday” give separate points with the same Monday label. Other clouds contain weights, such as one embedding per residue in a modular-addition network. The {{sci.n_real}} datasets include model observations, toy networks and controls. [Sibling shape-fitting project](https://github.com/BurnyCoder/shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability) · [Pinned calendar extraction](https://github.com/BurnyCoder/shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability/blob/4c5f3b665381380c81af22827bb3959032dac417/src/neurogeom/realdata/llm_sets.py#L110-L132) · [Dataset inventory](results/science/dataset_assessment.csv)

**Motivation.** Interpretability researchers have found shapes in several kinds of neural representation.

- Engels et al. found circular weekday and month representations and intervened on calendar subspaces. Yedidia visualized a helix in GPT-2 small’s positional embeddings projected onto three PCs. An open helix winds around an axis and still has two ends. That distinction matters when interpreting a round-looking plot. [Engels et al., ICLR 2025](https://arxiv.org/abs/2405.14860) · [Yedidia, 2023](https://www.lesswrong.com/posts/qvWP3aBDBaqXvPNhS/gpt-2-s-positional-embedding-matrix-is-a-helix)
- Nanda et al. traced grokked modular addition to sine and cosine components at learned frequencies. Those frequencies give concrete predictions for the order of the residues around a circle. Modell et al. showed approximate loops for colour names and dates of the year in projections of text embeddings. [Nanda et al., 2023](https://arxiv.org/abs/2301.05217) · [Modell et al., 2025, Figure 1](https://arxiv.org/abs/2505.18235)
- Wurgaft et al. moved activations along a fitted manifold during a model’s forward pass. In their weekday experiment, output probability shifted through adjacent days in order, Monday → Tuesday → Wednesday → Thursday. This motivates looking for paths that could guide steering. [Wurgaft et al., 2026, §3.2](https://arxiv.org/html/2605.05115v1) · [Goodfire’s illustrated explanation](https://www.goodfire.com/research/manifold-steering) · [The Neural Geometry series](https://www.goodfire.com/research/neural-geometry)

**The question here.** Is there a hole you can travel around in the measured point cloud, and does following the semantic cycle go around that hole exactly once? We compare the source’s fitted shape with a direct measurement on the same points. A path that meets both geometric and semantic criteria is a candidate for an intervention. Whether moving along it changes this model’s answers in order is the amended primary hypothesis, H6. Both its simulated and model-intervention stages remain **untested**. [Study contribution and related work](reports/state-of-the-art-review.md) · [Registration and amendments](reports/preregistration.md) · [Steering design](reports/exp6_steering.md)

**What we found.** The full registered observational test passes for **{{exp3.H1A}} of three primary datasets by fitted shape and {{exp3.H1B}} by persistent homology**. Weekdays, months and modular residues fail at different steps. Residues align and wind once in three dimensions, then lose the required coordinate in ten PCs. [Paper](paper/main.pdf) · [Condition-by-condition results](results/science/decisions.csv)

**26 November 2026 scientific audit.** Including connected components gives full-vector agreement on **{{sci.h4_full}}/{{sci.n_real}}** real datasets. The corrected flagged-cloud false-positive count is **{{sci.fpr.all.flag.hits}}/{{sci.fpr.all.flag.n}}**. Persistence beats the fitted-family baseline on arcs and the sphere family under the registered catalog convention. Both rankings reverse when the target uses the actual angular domains, with the same predictions and eligible examples. [Independent review and claim ledger](reports/reviews/2026-11-26-scientific-audit.md) · [Comparison with paired intervals](results/science/benchmark.csv) · [False-positive cohorts](results/science/false_positives.csv)


[Animated visualizations](#animated-visualizations) · [Interactive cloud explorer](https://burnycoder.github.io/topology-of-neural-geometry-in-llm-mechanistic-interpretability/) · [Interactive examples](https://burnycoder.github.io/topology-of-neural-geometry-in-llm-mechanistic-interpretability/examples.html) · [Public audit tables](https://burnycoder.github.io/topology-of-neural-geometry-in-llm-mechanistic-interpretability/scientific-audit.html) · [Inputs and results on Hugging Face](https://huggingface.co/datasets/BurnyCoder/topology-of-neural-geometry)

<a id="results"></a>

## What we found, in plain words

Imagine placing a small ball around every activation and slowly increasing the radius. A loop can appear when neighbouring balls meet and disappear when they fill its centre. We first ask how long that loop lasts relative to loops in simulated clouds with a similar spread and sampling design. We then ask whether the *labels* travel around it. Following Monday → Tuesday → … → Sunday → Monday should make one complete turn. A loop confined to different prompts for Monday would answer a different question. [Worked example with a toy week](docs/worked_example.md) · [Interactive walkthrough](https://burnycoder.github.io/topology-of-neural-geometry-in-llm-mechanistic-interpretability/worked_example.html)

![Selected projected loops in residues, months and hues, and enclosing shells in toy networks](docs/figures/fig_highlights.png)

The top row shows each selected cloud’s most persistent loop. It had to pass a Benjamini–Hochberg correction across clouds, and the labels had to wind once along the drawn path. Both were post hoc display criteria. The bottom row shows the toy networks whose most persistent void passed the corresponding correction. Each point in those panels represents a feature direction in a small model of superposition. [Selection rules](src/neurotopo/report/examples.py) · [Loop measurements](reports/loops.md) · [Void measurements](reports/voids.md) · [Elhage et al. on toy models](https://transformer-circuits.pub/2022/toy_model/index.html)

### Animated visualizations

![Growing balls around each point in the highlighted clouds, viewed in 3D](docs/figures/anim_highlights_3d.gif)

**Watch a loop or void form and fill.** The balls grow at the same radius across clouds, each normalized to unit RMS radius. The camera turns while the radius increases. A foreground ball can obscure a hole that is still open. The status in each panel follows the feature’s measured birth and death radii. [Highlighted features and intervals](src/neurotopo/report/examples.py)

![Cross-sections through the same loops and voids as the radius grows](docs/figures/anim_highlights.gif)

**Look inside the same clouds.** In a slice, a ball at distance *h* from the plane cuts a disk of radius √(r² − h²) when *h* ≤ *r*. A heavy red path or shell marks the selected interval while it is alive. Blue marks a region near the illustrated void centre that the growing balls still leave empty. [How the frames are constructed](src/neurotopo/report/figures.py) · [Interactive radius slider](https://burnycoder.github.io/topology-of-neural-geometry-in-llm-mechanistic-interpretability/examples.html)

![Growing alpha complexes above the birth and death diagrams for the example datasets](docs/figures/anim_examples.gif)

**Follow one loop into its persistence diagram.** The upper panels show the edges present at the current radius. Below, each dot marks a loop’s birth and death. The ring marks the loop with the largest death-to-birth ratio. A loop that dies before any two concept clusters touch is confined to one cluster. [Worked example with distances and radii](docs/worked_example.md)

![Rotating 3D projections for hues, residues, months and weekdays](docs/figures/anim_clouds.gif)

**Inspect the point clouds from different angles.** Here the points stay fixed while the viewpoint rotates. Colour marks position in the semantic cycle. The residue panel uses the frequency selected by the alignment test. [Traversal measurements](results/exp3/method_b.json)

<a id="output-examples-test-sets-controls-and-the-null"></a>

### Findings in the measured projections

| Dataset or group | Evidence and scope |
|---|---|
| Weekdays | The top-three-PC loop test gives p = {{exp2.weekdays.p_top_loop}}. The leading loop fills at radius {{audit.loc.weekdays.death:3}}, before prompts for any two weekdays touch ({{audit.loc.weekdays.connect:3}}). The fitted open helix can order days by angle around its axis. H1-A requires a hole in the fit itself. |
| Months | The 3D loop passes (p = {{exp2.months.p_top_loop}}). The short persistence interval leaves the registered circle coordinate unavailable. Relaxing the setting after the analysis gives alignment R = {{exp3ph.months.3d.R:2}} and winding {{exp3ph.months.3d.w}}. The December–January step is {{audit.loc.months.lastfirst:1}} times the median step. A nearly closed arc remains compatible with the observations. |
| Residues mod 113 | Order the residues by {{exp3.grok.thetaB.k}} × residue modulo 113. That sequence aligns with the registered 3D coordinate (R = {{exp3.grok.thetaB.R:3}}) and winds once. The leading loop exceeds its 3D reference (p = {{exp2.grok.p_top_loop}}). The required ten-PC coordinate is unavailable. |
| Days with times | The leading 3D loop exceeds its Gaussian reference (p = {{exp2.daystime.p_top_loop}}) and fills at {{audit.loc.daystime.death:3}}, within a single day’s prompts. That location explains how a loop can pass the statistical test while the day-of-week traversal fails H3. |
| Colour hue | Hue winds once in the registered 3D coordinate (R = {{exp3.colors.thetaB.R:3}}). The prompt colours’ own RGB triples also give a hue-aligned loop (loop p = {{audit.rgb.p}}). Stimulus design is a competing explanation. The experiment leaves the model mechanism unresolved. |
| Ordinal concepts and controls | The registered conjunction passes for none. Some ordinal concepts exceed a ten-PC loop reference. Negative controls bound what we saw in this sample, and the low sensitivity on primary datasets limits claims about specificity. |

[Per-dataset measurements and conditional uncertainty](results/science/dataset_assessment.csv) · [Coordinates and winding](results/exp3/method_b.json) · [Relaxed coordinates](results/exp3/posthoc_relaxed_range.json) · [Control outcomes](reports/exp3_cyclic.md) · [RGB and localisation](results/exp7_audit/summary.json)

#### Sources of the observations and fits

The calendar data use the named day or month token at Llama-3.1-8B hidden-state index 5. Hues, years, ages, temperatures and days with times use the last prompt token at index 19. The city truth statements use index 12. The counting sets average activations by character count since the last newline in Llama-3.1-8B and Pythia-410m. Each GPT-2 position and each modular residue supplies a row of a weight matrix. The [dataset and layer guide](reports/summary.md#datasets-from-the-source-project) and [individual measurements](reports/findings_per_dataset.md) identify all models, controls and sampling units.

The shape fitter assigns all three primary clouds to open helices. Their margin ratios are {{exp0.weekdays.rho:2}} for weekdays, {{exp0.months.rho:2}} for months and {{exp0.grok.rho:2}} for residues. Fitted azimuth also winds once for {{exp0.gp_wind1}} of {{exp0.gp_helix_n}} smooth-process controls fitted as helices. On the month fit a second harmonic describes axial height with R² = {{coords.months.harmonic.h2:2}}. The fitted harmonic assumes periodicity. The measured December–January step provides a separate closure diagnostic. [Coordinates on fitted shapes](reports/coords_check.md) · [Fits, margins and dense-sampling checks](reports/exp0_analytic.md)

Two exploratory comparisons show what the fit can miss. The GPT-2 position fit calls a sphere, yet its leading observed void has p = {{exp2.wpos.p_top_void}} against the fitted Gaussian reference. The city-statement prediction of two components gives {{exp2.truth.b0}} by the tuned component estimator. That test asks about separation into connected groups. A supervised direction can discriminate labels even when a cloud has one connected group. [Point-cloud invariants](reports/exp2_invariants.md) · [Geometry of Truth](https://arxiv.org/abs/2310.06824)

<a id="preregistered-verdicts-and-findings-per-dataset"></a>

### Results by hypothesis and control group

Read across a row to see where a proposed semantic loop stops meeting the criteria. The 3D traversal column requires a loop, alignment with the labels and one turn. The next column also requires the ten-PC coordinate to align and wind once. The last column relaxes the coordinate setting after seeing the results. The primary H1 decision uses Holm correction across the six planned alignments. The condition-by-condition file records failed conditions and unavailable coordinates separately. [Registered decisions](results/science/decisions.csv) · [H1–H6 evidence matrix](results/science/matrix.csv)

<!-- BEGIN:readme_roles -->
<!-- END:readme_roles -->

For H4, A’s catalog vector agrees with B’s component estimate and counts of detected loops and voids across radii in {{sci.h4_full}}/{{sci.n_real}} datasets. Comparing just the loop and void counts yields {{sci.h4_partial}}/{{sci.n_real}}. The registered comparison of criteria for distinguishing cyclic from ordinal concepts gives balanced accuracy {{exp3.H4.conj_B:2}} for each criterion. All three missed every cyclic positive under those rules. H5 evaluates the instrument on generated shapes below. H6 requires a steering experiment. [H4 vectors by dataset](results/science/h4_datasets.csv) · [Hypothesis outcomes](results/science/hypotheses.json)

![Examples of projected activation clouds and controls](docs/figures/fig_examples.png)

The upper panels show two PCs for display. In the lower panels, each bar is the most persistent 3D loop’s death-to-birth ratio divided by the null’s 95th percentile. A bar above the dashed line can come from structure *within* a concept. The weekday and days-with-times localisations in the table show how to read one. [Measurements behind the figure](results/exp2/invariants.csv) · [Localisation check](reports/exp7_audit.md)

#### Loop order, projections and negative controls

![Angular traversal and concept order for the selected clouds](docs/figures/fig_traversal.png)

The traversal plot compares the semantic angle with the measured angle. Colour indicates semantic position. A strong alignment describes the order of the labels in that projection. The intervention that would test its effect on model outputs is H6. [Traversal measurements](results/exp3/method_b.json) · [Steering design](reports/exp6_steering.md)

![Projected clouds with loop and void persistence diagrams](docs/figures/fig_real_gallery.png)

![Leading loop statistics against each cloud’s Gaussian reference](docs/figures/fig_null_tests.png)

![Ten-PC loop statistics and the matched null thresholds](docs/figures/fig_top10.png)

Each reference uses the corresponding cloud’s design. The ten-PC plot measures a Rips loop statistic. The registered robustness condition also needs a circle coordinate and the correct semantic traversal in those PCs. [Projection checks](reports/exp4_exp5.md) · [Matched ten-PC references](results/exp5/topk_null.csv)

<a id="method-b-on-key-clouds-exp2-exp3"></a>

#### Loop detection, alignment and winding by dataset

| Dataset | 3D death/birth | Null 95th percentile | 3D loop p | BH q | Registered 3D alignment R, winding | Relaxed 3D R, winding (post hoc) | Ten-PC Rips ratio vs 95th percentile, nominal p (post hoc) |
|---|---:|---:|---:|---:|---|---|---|
| colours (hue) | {{exp2.colors.top_pi1:2}} | {{exp2.colors.null_q95_pi1:2}} | {{exp2.colors.p_top_loop}} | {{exp2.colors.q_loop}} | {{exp3.colors.thetaB.R:2}}, {{exp3.colors.thetaB.w}} | {{exp3ph.colors.3d.R:2}}, {{exp3ph.colors.3d.w}} | {{exp5.top10.colors.pi:2}} vs {{exp5.top10.colors.q95:2}}, p = {{exp5.top10.colors.p}} |
| grokked residues (k = {{exp3.grok.thetaB.k}}) | {{exp2.grok.top_pi1:2}} | {{exp2.grok.null_q95_pi1:2}} | {{exp2.grok.p_top_loop}} | {{exp2.grok.q_loop}} | {{exp3.grok.thetaB.R:2}}, {{exp3.grok.thetaB.w}} | {{exp3ph.grok.3d.R:2}}, {{exp3ph.grok.3d.w}} | {{exp5.top10.grok.pi:2}} vs {{exp5.top10.grok.q95:2}}, p = {{exp5.top10.grok.p}} |
| months | {{exp2.months.top_pi1:2}} | {{exp2.months.null_q95_pi1:2}} | {{exp2.months.p_top_loop}} | {{exp2.months.q_loop}} | no coordinate | {{exp3ph.months.3d.R:2}}, {{exp3ph.months.3d.w}} | {{exp5.top10.months.pi:2}} vs {{exp5.top10.months.q95:2}}, p = {{exp5.top10.months.p}} |
| days with times (day) | {{exp2.daystime.top_pi1:2}} | {{exp2.daystime.null_q95_pi1:2}} | {{exp2.daystime.p_top_loop}} | {{exp2.daystime.q_loop}} | no coordinate | {{exp3ph.daystime.3d.R:2}}, {{exp3ph.daystime.3d.w}} | {{exp5.top10.daystime.pi:2}} vs {{exp5.top10.daystime.q95:2}}, p = {{exp5.top10.daystime.p}} |
| weekdays | {{exp2.weekdays.top_pi1:2}} | {{exp2.weekdays.null_q95_pi1:2}} | {{exp2.weekdays.p_top_loop}} | {{exp2.weekdays.q_loop}} | no coordinate | {{exp3ph.weekdays.3d.R:2}}, {{exp3ph.weekdays.3d.w}} | {{exp5.top10.weekdays.pi:2}} vs {{exp5.top10.weekdays.q95:2}}, p = {{exp5.top10.weekdays.p}} |
| years | {{exp2.years.top_pi1:2}} | {{exp2.years.null_q95_pi1:2}} | {{exp2.years.p_top_loop}} | {{exp2.years.q_loop}} | no coordinate | {{exp3ph.years.3d.R:2}}, {{exp3ph.years.3d.w}} | {{exp5.top10.years.pi:2}} vs {{exp5.top10.years.q95:2}}, p = {{exp5.top10.years.p}} |
| GPT-2 positions | {{exp2.wpos.top_pi1:2}} | {{exp2.wpos.null_q95_pi1:2}} | {{exp2.wpos.p_top_loop}} | {{exp2.wpos.q_loop}} | no coordinate | {{exp3ph.wpos.3d.R:2}}, {{exp3ph.wpos.3d.w}} | {{exp5.top10.wpos.pi:2}} vs {{exp5.top10.wpos.q95:2}}, p = {{exp5.top10.wpos.p}} |

The loop p-value compares the strongest alpha loop with simulated clouds. The q-value adjusts these loop tests across the {{sci.n_real}} datasets. Traversal uses a separate landmark Rips calculation. “No coordinate” means the registered construction could not supply an angle. A displayed winding of zero means angles were available and the ordered labels made zero net turns. [Loop tests](results/exp2/invariants.csv) · [Registered coordinates](results/exp3/method_b.json) · [Relaxed coordinates](results/exp3/posthoc_relaxed_range.json) · [Projection checks](reports/exp4_exp5.md)

<a id="evaluation-scores-method-vs-baselines-controls-and-ablations"></a>

#### Sensitivity to projection, prompts, subsampling and seed

| Change | Observed sensitivity |
|---|---|
| Replace the 3D alpha complex with Rips | Leading loop ratio for hues {{exp5.colors.alpha3_pi1:2}} → {{exp5.colors.rips3_pi1:2}}, months {{exp5.months.alpha3_pi1:2}} → {{exp5.months.rips3_pi1:2}}, weekdays {{exp5.weekdays.alpha3_pi1:2}} → {{exp5.weekdays.rips3_pi1:2}}. |
| Remove the prompt-offset means | Loop p-values change from {{exp2.months.p_top_loop}} to {{exp5.offset.months.p_loop}} for months and {{exp2.weekdays.p_top_loop}} to {{exp5.offset.weekdays.p_loop}} for weekdays. |
| Change the Monte Carlo seed | The original residue loop p-value is {{exp2.grok.p_top_loop}}. The two alternate seeds give {{exp5.seed1.grok.p_loop}} and {{exp5.seed2.grok.p_loop}}. |
| Subsample the observations and match the reference to the smaller sample size | Fraction retaining a 3D loop above threshold is {{audit.stab.colors.matched:2}} for hues, {{audit.stab.months.matched:2}} for months, {{audit.stab.grok.matched:2}} for residues and {{audit.stab.daystime.matched:2}} for days with times. |
| Apply the ten-PC loop test to smooth random curves | {{audit4.n_sig}} of {{audit4.n}} exceed their references. This control covers the particular random walks and Gaussian processes generated here. |
| Vary the noise estimate for Method A | The margin screen admits {{exp5.resolvable.rho_main}} fits with the main estimate, {{exp5.resolvable.rho_median_only}} using the median term alone, and {{exp5.resolvable.rho_coverage_x2}} when doubling the coverage term. |

Seed changes probe Monte Carlo variability. Subsampling probes dependence on the measured observations. Neither supplies new checkpoints or prompt distributions. [Robustness estimates](reports/exp4_exp5.md) · [Subsample analysis](reports/exp7_audit.md) · [Smooth-curve controls](results/exp9_audit4/c1_top10.csv)

### Read the loops and voids in the figures

A persistence diagram records when a feature appears (birth radius) and when it fills (death radius). The highlighted point for a loop or triangle for a void identifies that interval. Many paths can represent the same loop. In the audit, {{sci.rep1.failed}} of {{sci.rep1.total}} candidate loop paths still carried older homology after their assigned interval ended. All {{sci.selected_paths}} paths selected for the loop gallery passed the birth-and-death check, as did all {{sci.rep2.total}} candidate void shells. The explorer identifies paths with failed checks. [Chain certificates](results/science/representatives.csv.gz) · [Illustrated glossary](docs/glossary.md)

![Slices through each highlighted loop and void before birth, during its interval and after death](docs/figures/fig_growing_balls.png)

Read across a row to compare the same slice before the feature appears, twice during its lifetime, and after it fills. Each row uses radii chosen from that feature’s own interval. [Slice construction](src/neurotopo/report/figures.py) · [Loop and void measurements](reports/findings_per_dataset.md)

![Toy weekday cloud at three radii, with its persistence diagram, null distribution and weekday angles](docs/figures/fig_toy.png)

In the synthetic week, a small loop can form within one weekday’s points before a larger loop connects the weekdays. The lower panels show the persistence ratios, the null comparison and the labels’ order around the measured coordinate. [Worked distances and tests](docs/worked_example.md) · [Interactive toy week](https://burnycoder.github.io/topology-of-neural-geometry-in-llm-mechanistic-interpretability/worked_example.html)

<a id="every-interesting-loop-post-hoc-d11"></a>
<a id="every-interesting-void-post-hoc-d10"></a>

#### Loop paths and void shells in the observed clouds and controls

![Paths for the leading loops in example clouds, with the corresponding diagram markers](docs/figures/fig_detected_loops.png)

![Triangle shells for selected voids in toy models, hues and position embeddings](docs/figures/fig_detected_voids.png)

![Six-feature toy model progressing from edges to a closed shell to a filled interior](docs/figures/fig_void_life.png)

The six-feature toy network makes the distinction visible. At radius {{life.tmsn6.birth:3}} triangles enclose a void. At {{life.tmsn6.death:3}} the interior fills. Its death/birth ratio is {{exp2.tmsn6.top_pi2:3}}, close to √(3/2) for the vertices of a regular octahedron. Across {{sci.n_real}} datasets the nominal void test flags {{exp2.n_void}} at p < 0.05. Only the {{exp2.n_void_q05}} toy networks with 6, 8 and 20 features pass the separate BH adjustment for voids. The 20-feature example exceeds its full-cloud reference in {{exp2.tmsn20.void_freq:3}} of 80% subsamples. The six-feature example does so in {{exp2.tmsn6.void_freq:3}}. These shell measurements describe arrangements of feature directions. In the hues panel, the illustrated pocket was selected for its empty radius and falls below its Gaussian reference threshold. [Void measurements and construction](reports/voids.md) · [Toy-network and control comparisons](results/exp2/invariants.csv)

![Gallery of loop paths selected by the exploratory search](docs/figures/fig_loop_gallery.png)

![Gallery of shells selected by the exploratory void search](docs/figures/fig_void_gallery.png)

The galleries include candidates selected for significance, size or semantic coverage. The reports give the rule, measurements and limitations for each displayed feature, including those from control clouds. [Loop gallery and criteria](reports/loops.md) · [Void gallery and criteria](reports/voids.md)

<a id="instrument-validation-on-synthetic-clouds-exp1"></a>

## Synthetic benchmark

The source fitter predicts a family for each cloud. Here the benchmark asks whether each estimator recovers the family’s *catalog topology* from noisy samples. The fixed test set contains {{exp0.test_clouds}} clouds from {{exp0.test_families}} families, spanning four sample-size bins and three noise bins. Threshold tuning and the family-to-target mapping use a separate stream of {{exp0.validation_clouds}} clouds. Gaussian-mixture targets describe component centres, polytope targets describe vertices, and an arc or cap’s reported closure follows the source convention. [Family definitions](docs/analytic_topology.md) · [Test catalog](results/exp0/synth_test_topology.csv.gz) · [Validation catalog](results/exp0/synth_val_topology.csv.gz) · [Source fitter checkpoint](https://huggingface.co/BurnyCoder/neurogeom-shape-fitter-main-s0)

Each estimator predicts a Betti vector describing components, loops and voids. The registered score averages eligible-cloud accuracy within each family, then weights the families equally. Polytopes are scored on components alone. P applies an empirical Gumbel score to alpha bars, S uses Rips H1, Ba uses validation-tuned thresholds, Bb uses the fitted family and its validation target, and Bc predicts the majority vector. MC is a fitted Gaussian comparator on a smaller subset. The threshold method and the family baseline both outperform P on the catalog target. [Scoring code](src/neurotopo/experiments/exp1_synthetic.py) · [Ground-truth conventions](docs/analytic_topology.md) · [Empirical score](https://doi.org/10.1038/s41598-023-37842-2)

On the registered catalog target, equal-family accuracy is **{{exp1.P.acc:3}}** for P, **{{exp1.Ba.acc:3}}** for the validation-tuned threshold and **{{exp1.Bb.acc:3}}** for the fitted-family baseline. The definition of closure changes the comparison for two families. [Benchmark scores](results/science/benchmark.csv)

| Family | Catalog P | Catalog Bb | Angular-domain P | Angular-domain Bb |
|---|---:|---:|---:|---:|
| Arc | {{sci.catalog.arc.P.accuracy:3}} | {{sci.catalog.arc.Bb.accuracy:3}} | {{sci.angular.arc.P.accuracy:3}} | {{sci.angular.arc.Bb.accuracy:3}} |
| Sphere or cap | {{sci.catalog.sphere.P.accuracy:3}} | {{sci.catalog.sphere.Bb.accuracy:3}} | {{sci.angular.sphere.P.accuracy:3}} | {{sci.angular.sphere.Bb.accuracy:3}} |

The raw-domain sensitivity keeps predictions and catalog eligibility fixed. It changes the target for a near-complete arc or cap when its generating angular interval still has a gap. The source's 0.98 cutoff is a reporting convention. Whole-chunk resampling supplies paired uncertainty. The flagged-cloud estimate {{sci.fpr.all.flag.rate:4}} remains below the registered 0.10 ablation threshold. [All scores and intervals](results/science/benchmark.csv) · [Individual angular fractions](results/science/angular_domains.csv) · [False positives](results/science/false_positives.csv)

![Catalog and raw angular-domain scoring for the same arc and sphere-family predictions](docs/figures/fig_scientific_audit.png)

### Estimator and control scores by family, size and noise

<!-- BEGIN:exp1 -->
<!-- END:exp1 -->

Two controls help interpret those scores. At radius 0.30 on unit shapes, the offset calculation gives the expected loop for a circle, the expected void for a sphere and neither feature for the gapped arc or cap. The tuned threshold Ba retains the closed-shape features. The empirical-score estimators P and S miss both on these particular samples. On the matched Gaussian-comparator subset of the noisy benchmark, the paired catalog accuracy difference P − MC is {{sci.p_vs_mc.P_minus_method:3}} (95% interval {{sci.p_vs_mc.difference_low:3}} to {{sci.p_vs_mc.difference_high:3}}). [Analytic control predictions](results/science/analytic_controls.csv) · [Paired subset scores](results/science/mc_subset.csv)

### Accuracy by margin and false positives by outlier flag

![Catalog accuracy with confidence intervals for the persistence estimators and baselines](docs/figures/fig_exp1_estimators.png)

![Catalog accuracy across bins of the feature-margin to noise ratio](docs/figures/fig_exp1_by_rho.png)

The dashed margin cutoff determines which clouds enter the registered accuracy table. The chart also shows the excluded bins. On the same {{exp1.well.n}} clouds with ρ<sub>A</sub> ≥ 4, equal weighting of families gives P {{exp1.well.P.acc:3}}, Ba {{exp1.well.Ba.acc:3}} and Bb {{exp1.well.Bb.acc:3}}. Equal weighting of clouds gives P {{exp1.rho4.P:3}} and Bb {{exp1.rho4.Bb:3}}, reversing their order. The subset contains {{exp1.well.n_torus}} tori, and {{exp1.well.trivial_frac_pct}}% of its clouds are blobs, disks or paraboloids. The registered H5 score weights families equally. This higher cutoff is exploratory. [Per-cloud predictions and eligibility](results/exp1/per_cloud.csv.gz) · [Margin analysis](results/exp1/summary.json) · [Paired family comparisons](results/science/benchmark.csv)

![False-positive rates for each estimator on eligible contractible catalog targets by outlier flag](docs/figures/fig_exp1_outliers.png)

For estimator P, {{sci.fpr.all.flag.hits}}/{{sci.fpr.all.flag.n}} proxy-flagged clouds and {{sci.fpr.all.unflag.hits}}/{{sci.fpr.all.unflag.n}} unflagged clouds contain an estimated loop or void. The eligible cohort includes open arcs and caps. A cloud is flagged if its greatest point-to-shape-sample distance exceeds {{exp1.out.factor:0}} times its median distance. P’s rate among flagged clouds ranges from {{exp1.out.sens.P.min:3}} to {{exp1.out.sens.P.max:3}} when the multiplier varies across {{exp1.out.sens.factors}} and the original cutoff. Which individual points the generator replaced was unavailable, so the rate difference describes an association. [Flag definition](src/neurotopo/experiments/exp1_synthetic.py) · [Counts and generator-chunk intervals](results/science/false_positives.csv)

<a id="methodology"></a>

## How the methods work

![Data flow from source clouds to fitted coordinates, persistence, and semantic tests](docs/figures/fig_pipeline.png)

1. **Start from the same observations.** Fetch the SHA-256-verified raw inputs and pinned shape fits. Centre the activations or weights, project onto the leading PCs, orient the axes as in the source export and normalize to unit RMS radius. The extra PCs for the robustness test come from the original observations. [Source export and reproduction](docs/reproduce_inputs.md) · [Dataset inventory](results/science/dataset_assessment.csv)
2. **Method A reads the fitted shape.** Its catalog Betti vector counts connected components, independent loops and enclosed voids. A complete ellipse has vector (1, 1, 0). An open helix has (1, 0, 0), however many turns it makes. The ratio ρ<sub>A</sub> = *m*/(2ν) compares a family-specific geometric margin with a noise and sample-spacing estimate. The eligibility cutoff is a heuristic. A reconstruction theorem also needs assumptions on the space and its sampling. [Family rules and topology references](docs/analytic_topology.md) · [Measured margins](results/exp0/real_topology.csv) · [Sampling theorem](https://doi.org/10.1007/s00454-008-9053-2)
3. **Method B measures the points across radii.** In three dimensions it builds an alpha complex over the field with two elements. It takes the square root of GUDHI’s stored squared radii before computing death/birth. A component, loop and void count can also be read at a shared characteristic radius. For the loop test, each of 999 simulated clouds contributes its largest ratio. The prompt-cluster reference redraws centres and holds within-concept offsets fixed. The other reference uses a fitted Gaussian covariance. Each draw goes through PCA. Estimating the null parameters makes these reference p-values approximate. [GUDHI filtration units](https://gudhi.inria.fr/python/latest/delaunay_complex_ref.html) · [Methods](docs/methodology.md) · [Nested calibration by design](results/science/calibration.csv)
4. **Test semantic traversal.** Method A provides an angle when the fit has a suitable circular parameter. Method B uses DREiMac to construct a circle-valued coordinate from a landmark Rips cohomology class over the field with 47 elements. This construction selects by interval length, whereas the alpha loop test selects by death/birth. For each coordinate, average the angles within each label, compare them with the expected phases in either orientation, and sum wrapped angular steps around the semantic order to get winding. Permuting concept labels keeps the prompts for one label together. For residues, each shuffle repeats the search over Fourier frequencies. The registered Method B test also requires alignment and unit winding in ten PCs. [DREiMac theory](https://dreimac.scikit-tda.org/en/latest/theory.html) · [Alignment and frequency search](src/neurotopo/stats/circular.py) · [Registered criteria](reports/preregistration.md) · [Condition-by-condition results](results/science/decisions.csv)

The contribution is the comparison on the same saved representations. A fitted circular parameter, a statistically unusual loop and a once-around semantic traversal each make different predictions. Testing all three, and publishing the conditions that failed, gives a way to evaluate a proposed steering path before an intervention. The explorer lets you select a dataset, vary the radius and click a persistence interval to see the points and labels involved. [Interactive explorer](https://burnycoder.github.io/topology-of-neural-geometry-in-llm-mechanistic-interpretability/) · [Methods and related work](reports/state-of-the-art-review.md) · [Worked example](docs/worked_example.md)

<a id="method-a-exact-topology-of-the-44-fitted-shapes-exp0"></a>
<a id="topological-similarity-between-clouds-exp4-exploratory"></a>

### Fitted shapes, power simulations and diagram similarity

![Geometric margins for the catalog fits in the observed datasets](docs/figures/fig_exp0_margin.png)

![Axial winding alignment against the closure gap for helix fits in cyclic concepts and process controls](docs/figures/fig_exp0_helix.png)

All three primary fits are open helices. A label can move around the axis of a helix and return to the same *azimuth* even while the curve advances in height. Comparing the gaps with the scale of the observations explains why fitting a helix leaves the topology of the sampled representation uncertain. [Fit parameters and margins](reports/exp0_analytic.md) · [Coordinates on fitted shapes](results/exp0/real_alignment.json)

![Simulated detection and traversal rates for rings at different projected variance shares](docs/figures/fig_power.png)

The solid curves measure detection of a loop in simulated concept clusters. The dashed curves add the registered traversal requirements for simulated rings. At the simulated weekday ring setting closest in top-three variance share, the loop test passed in {{audit.power.k7.ring.nearest_count}} of 40 replicates (exact 95% interval {{audit.power.k7.ring.ci_lo:2}} to {{audit.power.k7.ring.ci_hi:2}} for the pass probability). Those clusters were tighter than the observed weekday clusters. Power depends on the assumed shape, spread and prompt design. [Power simulation results](results/power/power_v2_summary.csv) · [Comparison with observed clusters](reports/exp7_audit.md)

![Map and dendrogram using bottleneck distances between thresholded persistence diagrams](docs/figures/fig_exp4.png)

The exploratory map compares datasets and ideal templates using bottleneck distances in absolute radius units. Clouds with empty retained diagrams coincide. The cyclic group’s exact cohesion test gives p = {{exp4.cohesion_p:3}}. A short interval in absolute units can still have a large death/birth ratio, which helps explain why this comparison added little discrimination. [Similarity method, controls and projection sensitivity](reports/exp4_exp5.md)

<a id="architecture-graph"></a>

### Architecture

```mermaid
flowchart TD
    input["Pinned fits, activations, weights and labels"] --> A["A · fitted family, margin and angular coordinate"]
    input --> B["B · alpha persistence, Gaussian reference and Rips coordinate"]
    A --> order["Compare measured angles with semantic order and winding"]
    B --> order
    order --> decision["Registered decisions and ten-PC robustness"]
    synth["Validation and test clouds with known parameters"] --> bench["Score estimators and baselines under both target conventions"]
    decision --> publication["Result tables, paper and interactive explorer"]
    bench --> publication
    decision -.-> H6["H6 · planned steering experiment"]
```

[Phase implementation](run.py) · [Experiment plan](reports/plan.md) · [Machine-readable analysis settings](configs/base.yaml)

<a id="installation-setup-and-usage"></a>

## Reproduce the results

Use Git with submodules, [uv](https://docs.astral.sh/uv/) and Python 3.11. The PDF phase uses pdfLaTeX with BibTeX, or Tectonic. For the final automated text check, install Poppler’s pdftotext or the Python package pypdf. Calculations run on CPU. The synthetic replay saves completed batches in `data/replay/exp1/` and resumes after interruption when the input manifest, parameters, code and lockfile match. Set `LOKY_MAX_CPU_COUNT` to a smaller worker count on memory-limited machines. The normal route reads the exported activations without loading a language model.

```bash
git clone --recursive https://github.com/BurnyCoder/topology-of-neural-geometry-in-llm-mechanistic-interpretability.git
cd topology-of-neural-geometry-in-llm-mechanistic-interpretability
uv sync --frozen
uv run --frozen pytest -q
uv run --frozen python run.py science
```

### What happens when you run it

`science` runs the experimental, exploratory and publication phases in the order below, then verifies the rebuilt outputs. `all` runs the same sequence through the PDF. You can also pass individual phase names to `run.py`. For example, `uv run --frozen python run.py report site pdf` rebuilds the figures, tables, paper and explorer from existing results. [Entry point](run.py) · [Settings](configs/base.yaml) · [Optional environment overrides](.env.example)

| Phase names, in execution order | What they give you |
|---|---|
| `fetch`, `exp0`, `coords` | Verify the manifest, compute catalog targets and margins, inspect coordinates on the fits. |
| `power`, `power2`, `exp1`, `exp1outliers` | Tune on validation, simulate detection power, score held-out synthetic clouds, and count false positives by outlier flag. |
| `exp2`, `exp3`, `exp3posthoc` | Measure model-data persistence and its matched reference, test registered traversals, then compute the relaxed coordinates. |
| `exp4`, `exp5`, `audit`, `audit3`, `audit4` | Compare datasets, probe projection and subsample sensitivity, localize loops, and check RGB and smooth-curve controls. |
| `toy`, `voids`, `loops` | Build the worked example and select candidates for the galleries. |
| `science-nulls`, `science-calibration`, `science-controls`, `science-cycles` | Replay null draws, test their calibration, recover known offsets and verify representative paths and shells. |
| `science-benchmark`, `science-cohorts`, `science-decisions`, `science-summary` | Recompute paired target sensitivities, false-positive cohorts and registered decisions, then collect audit evidence. |
| `report`, `site`, `pdf`, `science-verify` | Render the outputs and check the published numbers against the results. The final verification phase runs in `science`. |

<a id="features"></a>
<a id="technologies"></a>
<a id="repository-layout"></a>

### Repository layout and tools

- **Inputs and predictions.** The pinned [shape-fitting source](external/shape-fitting) supplies projections, labels and fits. The [Hugging Face dataset](https://huggingface.co/datasets/BurnyCoder/topology-of-neural-geometry) supplies the raw arrays for reprojecting and scoring. To regenerate the source exports, follow the [input reproduction guide](docs/reproduce_inputs.md).
- **Analysis.** [Analytic topology](src/neurotopo/analytic), [persistent homology](src/neurotopo/tda), [semantic statistics](src/neurotopo/stats), [experiment phases](src/neurotopo/experiments) and [scientific audit](src/neurotopo/science) implement the calculations. Python uses NumPy, SciPy, scikit-learn and pandas for numerical work, GUDHI for alpha complexes and bottleneck distances, ripser.py for Rips persistence and DREiMac for circular coordinates. [Pinned dependencies](uv.lock)
- **Results and publication.** [Machine-readable outputs](results/), [timestamped run logs](logs/) and [experiment notes](reports/experiments/experiments.md) document what ran. The [report builder](src/neurotopo/report) populates this [README template](README.template.md), the [report templates](reports/templates) and figures from those outputs. The [static explorer](docs/index.html) uses Plotly.js and the [paper](paper/main.tex) uses LaTeX.
- **Steering.** The [intervention code](src/neurotopo/steering) and the [H6 run design](reports/exp6_steering.md) describe the separate decoder and model experiments. The observational reproduction command runs neither stage.

## Evidence and remaining questions

**Closest comparisons.** Gardinazzi et al. followed month-token topology across network layers using zigzag persistence. David and Fomin compared centroid clouds after imposing different structures on the same tokens. A public calendar-feature reimplementation compares ordered loops with a covariance-matched Gaussian reference. Gupta et al. report step-like behavioural responses to early-layer weekday steering. These studies motivate distinct tests of label order, continuity and model behaviour. [Gardinazzi et al.](https://arxiv.org/html/2410.11042) · [David and Fomin, Appendix I](https://arxiv.org/html/2607.24425v1) · [Calendar-feature reimplementation](https://github.com/shouvik-majumder/circular-features) · [Gupta et al.](https://arxiv.org/html/2610.37796v1)

The [experiment-by-experiment index](reports/summary.md#experiments-overview) links the fit analysis, power simulations, benchmark, control tests, galleries and proposed intervention. The earlier [math review](reports/reviews/math-fact-check.md), [second math review](reports/reviews/math-fact-check-2.md) and [projection audit](reports/reviews/independent-audit.md) retain their dated scope.

An earlier clean clone on {{replication.date}} reproduced {{replication.identical}}/{{replication.files}} result files using the tolerances in its comparison record. The expanded November replay covers the later phases and the audited outputs. [Earlier replication](results/replication.json) · [Expanded numerical replication](results/science/reproduction.json)

The [archived guide before the November audit](https://github.com/BurnyCoder/topology-of-neural-geometry-in-llm-mechanistic-interpretability/blob/880e7a353c2172f019ef449cc0ff3666a39955b3/README.md) preserves the earlier presentation. The [scientific audit](reports/reviews/2026-11-26-scientific-audit.md) records the changes to the findings. The [December content review](reports/reviews/2026-12-01-content-preservation.md) identifies figures, methods, controls and navigation restored from that version.

- [Independent audit](reports/reviews/2026-11-26-scientific-audit.md), [machine-readable claim ledger](results/science/claims.csv), [chronology and deviations](reports/deviations.md), [summary](reports/summary.md) and [run plan](reports/plan.md).
- [Literature review](reports/literature-review.md), [state of the art](reports/state-of-the-art-review.md), [methodology](docs/methodology.md) and [glossary](docs/glossary.md).
- [Synthetic controls](results/science/analytic_controls.csv), [benchmark](reports/exp1_synthetic.md), [projection sensitivity](reports/exp4_exp5.md) and [per-dataset findings](reports/findings_per_dataset.md).

### To do

- **Test the steering prediction (H6).** The offline stage looks at a held-out decoder along candidate paths. The intervention stage changes a model activation and reads its output, with random loops and other paths as controls. Both stages are pending. [Registered steering design](reports/exp6_steering.md) · [Per-dataset requirements](results/science/h6_datasets.csv)
- **Separate stimulus design from learned geometry.** Colour-name prompts and random-initialization controls could help distinguish the observed hue ordering from the cyclic RGB sampling design. More prompt templates per weekday could test the sensitivity of the weekday result to sampling. [Stimulus and power checks](reports/exp7_audit.md) · [Run plan](reports/plan.md)
- **Revisit the shape and distance baselines.** The optional Exp0b would refit the synthetic clouds with the released checkpoint and score its fitted parameters. Separate proposed checks concern thin torus features and whether comparing diagrams in relative units changes the exploratory similarity result. [Exp0b plan](reports/preregistration.md) · [Family-specific recovery](reports/exp1_synthetic.md) · [Similarity analysis](reports/exp4_exp5.md)
- **Distinguish a closed ring from a nearly closed arc.** The current reference is Gaussian. Comparing fitted smooth open curves with closed alternatives at matched sampling and noise would address the topology question more directly. [Null-specificity experiment](reports/exp8_audit3.md) · [Projection and similarity limitations](reports/exp4_exp5.md)

## License

MIT for this repository. Bundled and runtime components retain their own licenses. [LICENSE](LICENSE) · [NOTICE](NOTICE)
