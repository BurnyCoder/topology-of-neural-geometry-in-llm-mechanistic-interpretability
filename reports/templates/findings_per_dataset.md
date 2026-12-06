# Findings per dataset

Date: 2026-11-26; updated 2026-12-06 (independent audit, D16). Code: `src/neurotopo/science/synthesis.py`, `src/neurotopo/report/build.py`. Results: `results/science/dataset_assessment.csv`.

Each row in the [dataset evidence table](../results/science/dataset_assessment.csv) identifies the design, sample size, fitted family, 3D loop and void ratios, reference ranks, multiplicity adjustments and subsampling retention. The table includes conditional Monte Carlo tail intervals and the higher-dimensional results where computed (34 of 44 datasets, combining Exp5 and Exp9 `C1_*` smooth-curve controls since D16). A blank higher-dimensional entry indicates missing measurement. Every dataset remains observational.

<!-- BEGIN:readme_roles -->
<!-- END:readme_roles -->

The registered H1-A and H1-B conjunctions fail in all three primary datasets. An open helix can show azimuthal order. Weekday loop p = {{exp2.weekdays.p_top_loop}}. Month loop p = {{exp2.months.p_top_loop}}, with no strict coordinate. Residues align in a frequency-reordered circle in 3D, then lack a strict top-ten coordinate. For days with times the leading path is localized to one cluster. Colours show hue alignment in 3D, with a related pattern in the RGB stimulus baseline. H2's false-positive rule is not triggered. [Fit and coordinate outcomes](../results/science/decisions.csv) · [Measured and refused coordinates](../results/exp3/method_b.json) · [Localisation](../results/exp7_audit/summary.json)

Full and partial A/B agreement differ for four datasets when estimated components are included. The entire vector pair and classification eligibility are listed for every dataset. Both H6 phases lack outcomes. [H4 table](../results/science/h4_datasets.csv) · [H6 register](../results/science/h6_datasets.csv) · [26 Nov 2026 audit](reviews/2026-11-26-scientific-audit.md) · [6 Dec 2026 independent audit](reviews/2026-12-06-independent-audit.md)

## Measured datasets

`Points` counts the sample size N. `Input dimensions` precedes PCA. The two `p` columns give nominal, design-matched Monte Carlo tail probabilities for the largest alpha death/birth ratio. The last two columns (`Loop BH q` and `Void BH q`) give the Benjamini–Hochberg (BH) adjustment across all 44 datasets, applied separately to loops and voids. The [full measurements](../results/science/dataset_assessment.csv) also report the upper reference quantiles, BH adjustments, subsample frequencies and separate ten-PC tests where available. Rows representing class means and rows representing individual prompts are different analysis units.

<!-- BEGIN:dataset_measurements -->
<!-- END:dataset_measurements -->

## Interpreting individual clouds

| Cloud | What explains the observation |
|---|---|
| Weekdays and weekday means | The leading prompt-cloud loop fills at {{audit.loc.weekdays.death:3}}, before two weekday groups touch at {{audit.loc.weekdays.connect:3}}. The last-to-first step is {{audit.loc.weekdays.lastfirst:2}} times the median step. A once-around fitted azimuth is also seen in {{exp0.gp_wind1}} of {{exp0.gp_helix_n}} smooth-process helix fits. [Localisation](../results/exp7_audit/summary.json) · [Fitted coordinates](coords_check.md) |
| Months and month means | The registered coordinate is unavailable. Relaxed settings give 3D R = {{exp3ph.months.3d.R:2}}, winding {{exp3ph.months.3d.w}}, and ten-PC winding {{exp3ph.months.top10.w}} on the prompt cloud. The December–January step is {{audit.loc.months.lastfirst:2}} times the median. On the fit, the second axial harmonic has R² = {{coords.months.harmonic.h2:2}}. A periodic harmonic assumes closure. [Relaxed coordinates](../results/exp3/posthoc_relaxed_range.json) · [Fit diagnostics](coords_check.md) |
| Days with times | H3 uses day of week. The leading loop dies at {{audit.loc.daystime.death:3}}, below the first between-day contact radius {{audit.loc.daystime.connect:3}}. The relaxed 3D day coordinate has winding {{exp3ph.daystime.3d.w}}. Its selected Rips interval is disjoint from the leading alpha interval on the comparison scale. [Interval comparison](exp3_cyclic.md) |
| Modular residues and checkpoints | In the trained embedding, reordering residue *a* by {{exp3.grok.thetaB.k}} × *a* mod 113 gives R = {{exp3.grok.thetaB.R:3}} and winding {{exp3.grok.thetaB.w}} in 3D. A size-matched subsample retains a loop above threshold in a fraction {{audit.stab.grok.matched:2}}. The initialization checkpoint has nominal loop p = {{exp2.grokinit.p_top_loop}} and BH q = {{exp2.grokinit.q_loop:3}}. An earlier training checkpoint is a distinct control. [Coordinate measurements](../results/exp3/method_b.json) · [Stability and Fourier components](exp7_audit.md) |
| Colour hue | Strict 3D R = {{exp3.colors.thetaB.R:3}} and winding {{exp3.colors.thetaB.w}}. The ten-PC alignment appears under the relaxed setting. The input RGB triples also give a hue-aligned loop. The largest-empty-radius colour pocket has void p = {{voids.colors.p}}. [Stimuli](exp7_audit.md) · [Pocket selection](voids.md) |
| Counts, years, temperature, age and GPT-2 positions | Ordered concepts may follow an open coordinate. For count and temperature the fitted curve parameter has Spearman correlation {{coords.counting.curve_parameter_s.value.rho:3}} and {{coords.temperature.curve_parameter_s.value.rho:3}} with value. GPT-2 positions are fitted by a catalog sphere, while the point-cloud void reference gives p = {{exp2.wpos.p_top_void}}. [Fit coordinates](coords_check.md) · [Different projections](exp4_exp5.md) |
| City truth statements | The exploratory prediction was two components. The tuned single-linkage estimate is {{exp2.truth.b0}} and the characteristic-scale count is {{exp2.truth.b0_rc}}. Supervised separation of truth labels is a separate question. [Component results](../results/exp2/invariants.csv) |
| Toy networks, smooth curves and initialization | In toy superposition networks, shells enclose spaces between feature directions. The six-feature shell's ratio is {{exp2.tmsn6.top_pi2:3}}. Random curves can also enclose exploratory pockets. The ten-PC smooth-curve comparison has {{audit4.n_sig}} reference exceedances among {{audit4.n}} clouds. The control rows above preserve the individual results. [Void gallery](voids.md) · [Process controls](../results/exp9_audit4/c1_top10.csv) |
