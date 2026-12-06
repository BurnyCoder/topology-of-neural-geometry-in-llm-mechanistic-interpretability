# Exp3: do semantically cyclic concepts travel around a hole? (H1–H4; post hoc D5)

Date: 2026-11-15; updated 2026-12-06 (independent audit, D16: full 27-item planned exploratory BH list including Exp4 cohesion). Code: `src/neurotopo/experiments/exp3_cyclic.py`, `exp3_posthoc.py`, `alignment.py`. Results: `results/exp3/`. Inspired by manifold steering ([Wurgaft et al. 2026](https://arxiv.org/abs/2605.05115)).

## Preregistered tests

- **H1-A** (Method A): the fitted shape has a resolvable hole, and θ_A alignment passes (Holm) with winding ±1.
- **H1-B** (Method B):
  - (a) a significant alpha loop;
  - (b) θ_B (DREiMac, `standard_range=True`) alignment, Holm-corrected over 6 tests;
  - (c) |winding| = 1;
  - (d) the same in the top-10 PCs.
- **H2:** the conjunctions fail on the 6 ordinal sets (7 and 12 bins), the 3 random-init controls and the 20 random-process controls.
- **H3:** days_time, day phase.
- **H4:** balanced accuracy of three criteria for separating cyclic from ordinal sets.

## Results

- **H1-A: 0/3.** All three primary fits are helices.
- **H1-B: 0/3.**
  - Weekdays: (a) no.
  - Months pass the 3D alpha test. The selected 3D Rips class dies before twice its birth scale, so DREiMac returns no strict coordinate. The 3D alignment and winding are unmeasured, and the registered conjunction fails. [Gate-level evidence](../results/science/decisions.csv)
  - Residues: (a) yes, (b) yes (Holm p = 6.0e-05), (c) yes, (d) no.
- **H2:** Method A not falsified, Method B not falsified. Ordinal sets passing: 0/6. Init controls: 0/3. Random-process controls: 0/20.
- **H3:** Method A fail, Method B fail.
- **H4:** balanced accuracy 0.50 (hole only, Method A), 0.50 (conjunction A), 0.50 (conjunction B). No criterion identified any cyclic set under the strict conjunctions.
- **Exploratory, colours:** a loop with hue alignment R = 0.949, winding -1.

## Post hoc (deviation D5): θ_B with `standard_range=False`

This changes no verdict.
- **Months:** 3D R = 0.72 (p = 1.0e-05), winding 1; top-10 R = 0.31, winding 0.
- **Residues:** 3D R = 0.96, winding -1; top-10 R = 0.20, winding 0.
- **Colours:** 3D R = 0.94, winding -1; top-10 R = 0.97, winding -1.
- **Weekdays:** 3D R = 0.06, winding 0.
- **Days with times (day):** 3D R = 0.18, winding 0. The chosen Rips interval is [0.40, 0.43]. Its range and that of the significant alpha interval have no scale in common under the audit's radius conversion. The alpha representative lies inside one day's cluster. [Range comparison and localisation](exp7_audit.md)
- **Overlap of the relaxed-range class with the significant alpha bar (audit D8):** months yes, residues yes, colours yes, weekdays no, days_time no.
- **Month means (12 points):** 3D R = 0.83, winding 1; top-10 winding 1.
- **Non-cyclic records with |winding| = 1** (ordinal sets and random-process controls, counting each dataset once over 3D and ten PCs): 1 (R1_gpt2_wpos). Among random-initialization controls (`C3_*`), |winding| = 1 appears for: C3_llama_months_init. [Exploratory coordinates](../results/exp3/posthoc_relaxed_range.json)
- **Exploratory Benjamini–Hochberg denominator (D16):** the table below includes all 27 planned exploratory tests (including unavailable coordinates at conservative p = 1.0 and Exp4 cyclic cohesion), reporting both `q_bh` across the full planned list and `q_bh_available` across the 6 available tests (5 measured alignments plus Exp4 cohesion).

<!-- BEGIN:exp3 -->
H1 (co-primary): Method A: 0/3 datasets pass, Method B: 0/3 datasets pass

| dataset | method | p raw | p Holm | pass | hole_resolvable | traversal | a_loop | b_align | c_wind1 | d_top10 |
|---|---|---|---|---|---|---|---|---|---|---|
| R5a_llama_weekdays | A | 1.000 | 1.000 | no | no | no | - | - | - | - |
| R5a_llama_weekdays | B | 1.000 | 1.000 | no | - | - | no | no | no | no |
| R5b_llama_months | A | 1.000 | 1.000 | no | no | no | - | - | - | - |
| R5b_llama_months | B | 1.000 | 1.000 | no | - | - | yes | no | no | no |
| R2_grokking_WE | A | 1.000 | 1.000 | no | no | no | - | - | - | - |
| R2_grokking_WE | B | 1.0e-05 | 6.0e-05 | no | - | - | yes | yes | yes | no |

H2 (specificity):

| method | ordinal sets passing (of 6) | init controls passing (of 3) | C1 controls passing (of 20) | C1 rate 95% CI | falsified |
|---|---|---|---|---|---|
| A | 0 | 0 | 0 | [0.00, 0.17] | no |
| B | 0 | 0 | 0 | [0.00, 0.17] | no |

H3 (R5c day phase): Method A: fail, Method B: fail

H4 balanced accuracy (cyclic vs ordinal): hole_only_A 0.500, conj_A 0.500, conj_B 0.500; exact McNemar: hole_only_A vs conj_A p = 1.000, hole_only_A vs conj_B p = 1.000, conj_A vs conj_B p = 1.000

Exploratory alignment and cohesion tests (BH q-values across all planned tests, plus measured-only q_bh_available):

| id | method | variable | available | R | p | q_bh | q_bh_available | winding | loop | kind |
|---|---|---|---|---|---|---|---|---|---|---|
| R7_llama_colors | B | hue | yes | 0.949 | 1.0e-05 | 6.8e-05 | 1.3e-05 | -1.000 | yes | - |
| R7_llama_colors | A | hue | yes | 0.984 | 1.0e-05 | 6.8e-05 | 1.3e-05 | 1.000 | - | hole |
| R5b_llama_months_means | A | month | yes | 0.927 | 1.0e-05 | 6.8e-05 | 1.3e-05 | 1.000 | - | axial winding (descriptive) |
| R6_llama_years | A | value mod 10 | yes | 0.561 | 0.002 | 0.008 | 0.002 | 0.000 | - | hole |
| R6_llama_years | A | value mod 100 | yes | 0.365 | 1.0e-05 | 6.8e-05 | 1.3e-05 | 0.000 | - | hole |
| R5a_llama_weekdays_means | B | day of week | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R5a_llama_weekdays_means | A | day of week | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| R5b_llama_months_means | B | month | no | - | — (unavailable) | 1.000 | - | - | yes | - |
| C3_grokking_WE_memorised | B | residue (max over k) | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_grokking_WE_memorised | A | residue (max over k) | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| C3_gpt2_wpos_init | B | value in 7 bins | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_gpt2_wpos_init | A | value in 7 bins | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| C3_gpt2_wpos_init | B | value in 12 bins | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_gpt2_wpos_init | A | value in 12 bins | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| C3_llama_counting_init | B | value in 7 bins | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_llama_counting_init | A | value in 7 bins | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| C3_llama_counting_init | B | value in 12 bins | no | - | — (unavailable) | 1.000 | - | - | no | - |
| C3_llama_counting_init | A | value in 12 bins | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| R6_llama_years | B | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R6_llama_years | B | value mod 100 | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R8a_llama_temperature | B | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R8a_llama_temperature | A | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| R8b_llama_age | B | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | no | - |
| R8b_llama_age | A | value mod 10 | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| R5c_llama_days_time | B | time of day | no | - | — (unavailable) | 1.000 | - | - | yes | - |
| R5c_llama_days_time | A | time of day | no | - | — (unavailable) | 1.000 | - | - | - | no hole |
| Exp4_cyclic_cohesion | B | cyclic group cohesion | yes | - | 1.000 | 1.000 | - | - | - | - |
<!-- END:exp3 -->

![travel around the hole](../docs/figures/fig_traversal.png)

Each dot is one concept, placed at the circular mean of its points' hole angle and coloured by its position in the semantic cycle. Chords join consecutive concepts. Winding ±1 measures the sum of wrapped steps. Exact cyclic order additionally requires consistent step direction.

## Interpretation

The weekday loop fails in 3D. Months pass that gate but lack a strict Rips coordinate. Residues align in a frequency-reordered circle in 3D, then lack a strict coordinate in ten PCs. H3 also fails. Hue has strict 3D alignment and relaxed ten-PC alignment. A separate RGB baseline shares the 3D pattern. Equating the input and activation mechanisms requires interventions. Label permutation uses a conditional exchangeability assumption. The reported winding closes the semantic sequence by a final principal-angle step. [All gates and denominators](../results/science/decisions.csv) · [Coordinate and Fourier frequency search](../results/exp3/method_b.json) · [Projection evidence](../results/science/dataset_assessment.csv) · [26 Nov 2026 scientific audit](reviews/2026-11-26-scientific-audit.md) · [6 Dec 2026 independent audit](reviews/2026-12-06-independent-audit.md)

## What the controls contribute

For the primary comparison the six registered 3D alignments share a Holm adjustment. A refused coordinate receives one for this decision and has no measured angle or winding. In H2 the ordinal and initialization controls use unadjusted tests. The registered falsification rule requires at least two ordinal passes or any designated initialization pass. The random walks and Gaussian processes are an additional empirical comparison. The strict rule also yields zero passes on the primary cyclic datasets. These observations cannot establish its sensitivity to a known semantic hole. [Registration and amendments](preregistration.md) · [Status and multiplicity for each eligible dataset](../results/science/decisions.csv)

The fitted helix azimuth and a circle-valued cohomology coordinate have separate geometric meanings. Weekday azimuth winds 1 on its fit, and 8 of 8 smooth-process controls fitted as helices wind once. The residue strict coordinate instead has R = 0.973 at frequency 20. Each permutation reselects its best frequency. The 3D alpha test ranks intervals by ratio and the Rips coordinate by additive lifetime in a different coefficient field. Overlap in their filtration ranges is a diagnostic. Attributing both to a single generator would need a mathematical correspondence. [Fit coordinates](coords_check.md) · [Alignment code](../src/neurotopo/stats/circular.py) · [Landmarks, coverage and refusals](../results/science/decisions.csv)
