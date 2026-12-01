# Exp2: persistent-homology invariants of the 44 real clouds (Method B)

Date: 2026-11-15; wording corrected 2026-11-22 (independent audit, D14). Code: `src/neurotopo/experiments/exp2_invariants.py`, `realdata.py`. Results: `results/exp2/`, with nulls cached in `results/nulls/`.

## Method

- **Alpha diagrams** (H0–H2, radius units) of each source-identical, RMS-normalised top-3 PCA cloud. The recomputed clouds match the source's stored points to better than 1e-3 of their scale.
- **Significance:** the maximum persistence ratio π = death/birth is compared with 999 draws of a design-matched null.
  - Cluster-centre null for prompt-template designs: weekdays, months, days_time, colours (concept = hue), and the random-init weekday and month controls.
  - Full-dimensional matched-covariance Gaussian for everything else.
  - Every null draw passes through the same top-3 PCA normalisation.
- **Descriptive extras:**
  - universal-null counts for alpha (A = ½) and Rips (A = 1);
  - b0 by the tuned single-linkage rule;
  - all three Betti numbers, χ and a Betti label at the characteristic scale r_c (b0 is read at r_c too since deviation D12; the label is not a homotopy class, because Betti numbers do not determine one);
  - a genus candidate, conditional on a connected closed orientable surface;
  - stability: the fraction of 200 subsamples of 80% (source seeds) whose top π exceeds the full cloud's null threshold.

## Results

The full estimated vector agrees with the fitted catalog vector on {{sci.h4_full}}/{{sci.n_real}} clouds. Restricting the comparison to H1 and H2 gives {{sci.h4_partial}}/{{sci.n_real}}. B uses the tuned component estimator and counts bars across scales. The Betti summary at r_c describes a separate scale-specific quantity. The table below reports descriptive topology and retention frequencies over subsamples. [Full paired estimates](../results/science/h4_datasets.csv) · [Independent null replay](../results/science/null_replay.csv)

<!-- BEGIN:exp2 -->
<!-- END:exp2 -->

The fitted Gaussian or cluster-centre reference preserves specified covariance or residual structure. It can reject open curves or caps. All projection and seed results concern this fixed corpus. Conditional Monte Carlo intervals and nested design-specific calibration are recorded in the audit. [Dataset evidence](../results/science/dataset_assessment.csv) · [Calibration](../results/science/calibration.csv) · [Independent scientific audit](reviews/2026-11-26-scientific-audit.md)

## Where the features occur

![Observed projections and their alpha persistence diagrams](../docs/figures/fig_real_gallery.png)

![Leading loop statistics against fitted null draws](../docs/figures/fig_null_tests.png)

The upper-tail result depends on the sampling design. For weekdays the leading loop dies at {{audit.loc.weekdays.death:3}}, before any two weekday groups touch at {{audit.loc.weekdays.connect:3}}. For days with times the corresponding radii are {{audit.loc.daystime.death:3}} and {{audit.loc.daystime.connect:3}}. A loop inside one group can exceed a null threshold while carrying no ordering of the groups. After the post hoc adjustment over the {{sci.n_real}} loop tests, {{exp2.n_loop_q05}} leading loops have BH q < 0.05. [Observed ratios and adjusted ranks](../results/exp2/invariants.csv) · [Localisation](exp7_audit.md)

In the GPT-2 position cloud, a sphere fit assigns a catalog void. The leading observed void has ratio {{exp2.wpos.top_pi2:2}} against reference quantile {{exp2.wpos.null_q95_pi2:2}}. In the city-statement cloud, the tuned component estimate is {{exp2.truth.b0}}, while the prediction specified two. Among the superposition models, the six-feature toy network has an octahedron-like shell with void ratio {{exp2.tmsn6.top_pi2:3}}. These comparisons show why the target of an inference matters: a fitted surface, the offset of sampled points and a mechanism require different evidence. [Fitted catalog](exp0_analytic.md) · [City and control rows](findings_per_dataset.md) · [Measured shells](voids.md)

The size-matched subsampling check retains the leading-loop threshold in fractions {{audit.stab.colors.matched:2}} for colours, {{audit.stab.months.matched:2}} for months and {{audit.stab.grok.matched:2}} for residues. These are frequencies under resampling the observed points. Gaussian reference tests can reject smooth caps or sheets, and recomputing the PCA basis can change the selected class. [Stability and eigenvalue gaps](exp7_audit.md) · [Null specificity simulations](exp8_audit3.md)
