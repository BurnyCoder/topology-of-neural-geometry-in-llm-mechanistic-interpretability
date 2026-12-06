# Experimental learnings

The [26 November independent replay](2026-11-26/learnings.md) records what changed about topology targets, false positives and displayed paths. The [6 December 2026 independent audit](../reviews/2026-12-06-independent-audit.md) records the D16 core, statistical, visual, UI and documentation fixes. [Deviations](../deviations.md) preserves the complete chronology of design corrections and exploratory checks.

## Key scientific and technical lessons across the study

1. **Literature & SOTA lessons (`literature-review.md`, `state-of-the-art-review.md`):**
   - Visual circles in low-dimensional PCA can arise from open helices ([Yedidia 2023](https://www.lesswrong.com/posts/qvWP3aBDBaqXvPNhS/gpt-2-s-positional-embedding-matrix-is-a-helix)), smooth random walks ([Antognini & Sohl-Dickstein 2018](https://arxiv.org/abs/1806.08805); [Shinn 2023](https://doi.org/10.1073/pnas.2311420120)), or distance-embedding horseshoes ([Diaconis et al. 2008](https://doi.org/10.1214/08-AOAS165)). Every observational loop claim therefore requires a design-matched null, label-permutation traversal test, and projection sensitivity check.
   - Strong universality of the left-Gumbel law fails in degree-one Čech counterexamples ([Heo 2026](https://arxiv.org/html/2610.08257v1)), so `P` and `S` must be treated and reported as empirical scores calibrated per sample size and noise bin rather than exact asymptotic p-values.
   - Observational geometry in one layer cannot substitute for causal steering ([Wurgaft et al. 2026](https://arxiv.org/abs/2605.05115); [Gupta et al. 2026](https://arxiv.org/abs/2610.37796)); H6 remains explicitly untested.

2. **Null-model and localisation pitfalls (D6, D8, D9, D14):**
   - **Within-cluster loops win max-$\pi$:** In prompt-template designs, the most persistent loop can die before any two concept clusters touch (weekdays, days with times). Comparing `death` against the exact connect radius `r_conn` catches this immediately (`exp7_audit.py`).
   - **Stimulus-space confounders:** The HLS color prompts (saturation $\ge 0.4$) already surround an empty hole in RGB space (`p = 0.001`), so activation-space hue loops require stimulus controls before attributing cyclicity to the model.
   - **Matched-covariance Gaussian nulls test non-Gaussianity, not holes:** In `exp8_audit3`, the 3D matched Gaussian reference flags `0.183` of hole-free synthetic shapes (`0.177` of contractible targets, especially curved surfaces and helices). Independent label-permutation traversal carries the positive 3D evidence for residues and hues.
   - **Smooth random curves do not explain ordinal top-10 loops:** Testing `exp9_independent_audit.py` on all 20 `C1_*` smooth controls yielded `0/20` exceedances (against exact rank rate `9/200 = 0.045`), falsifying the hypothesis that ordinal top-10 Rips loops are generic smooth-curve PCA artefacts.

3. **Target conventions, eligibility, and chain verification (D12, D15):**
   - **Catalog vs. angular domain:** Source rounding of arcs/caps at angular fraction $\ge 0.98$ changes the target for 1,042 eligible arcs and 767 eligible spheres; scoring actual angular domains reverses `P` vs. `Bb` on both families with identical predictions.
   - **Representative paths vs. homology classes:** Shortest birth-edge paths can carry an older class past paired death (`329/10,729` H1 paths failed boundary-at-death certification; all 9 selected gallery loops and all 4,759 H2 shells passed).

4. **Software, numerical, and presentation bugs caught in D16 (6 December 2026):**
   - **Consistent preprocessing across analyses:** Failing to enforce `b0_minfrac = 0.02` in `exp4_similarity.py` created a spurious singleton H0 outlier on `C3_llama_counting_init` (`d = 2.036`) and biased cyclic cohesion (`p = 0.581` → `1.000`).
   - **Full-sample spacing & independent RNG streams:** Slicing `pts[:2000]` on 10,000-point surfaces underestimated spacing density by $\sqrt{5}$ in `exp0_analytic.py`; omitting `arrangement` index from RNG seeds in `power.py` coupled `ring`/`arc300`/`random` replicates.
   - **Concept metadata vs. feature directions:** Treating `NO_CONCEPTS` datasets (toy superposition models) as 7 binned concepts fabricated `"4 of 7 concepts"` on 5-point clouds; returning `n_concepts = 0` (`— (feature directions)`) eliminates the hallucination.
   - **Publication pipeline hygiene:** Case-colliding template keys (`toy.n` vs. `toy.N`) generated duplicate `\NToyN` macros in `paper/generated/numbers.tex`, and a fixed `RMAX = 1.5` in `docs/index.html` clipped `C3_llama_counting_init`'s `[4.40, 4.54]` bar. Automated checks in `check_publication.py` and unit tests now guard both permanently.
