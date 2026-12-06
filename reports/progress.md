# Progress

**6 December 2026.** Completed an independent, strictly CPU-only full-repository scientific and technical audit conducted blind to prior reviews ([2026-12-06 independent audit](reviews/2026-12-06-independent-audit.md), [Deviation D16](deviations.md)).
- **Confirmed unchanged:** every preregistered confirmatory verdict (`H1-A = 0/3`, `H1-B = 0/3`, `H2` not falsified, `H3` fail, `H4` balanced accuracy `0.50` / full-vector agreement `27/44`, `H5 = 0.618`, `H6 = untested`), and all 26 arXiv IDs and 28 DOIs verified live.
- **Fixed & selectively rerun on CPU:** core math/library guards (`pca.py`, `invariants.py`, `ground_truth.py`, `stats/circular.py`, `tda/circular.py`, `steering/*`, `log.py`, `config.py`, joblib 404 URL); Exp4 H0 `b0_minfrac` consistency (`p = 1.000`, removing the `C3_llama_counting_init` outlier); Exp0 10,000-point surface spacing (`227/230` resolved dense checks); Exp1 polytope per-dim exclusion and joint chunk bootstrap CI parity; Exp3 full 27-item planned exploratory BH list; Power2 independent per-arrangement RNG seeds; Exp7/Exp8 `steps[:-1]` closure ratio, polytope-free `false_loop`, and per-arrangement `top3` matching; Exp9 exact exchangeable rank rate `9/200 = 0.045`; loops/voids `NO_CONCEPTS` handling (`n_concepts = 0` on toy models); `dataset_assessment.csv` 34/44 top-10 Rips join and void certification.
- **Publication, visual & UI fixes:** unique LaTeX macro generation in `numbers.py` (fixing duplicate `\NToyN`), removed 7 stale Nov 22 LaTeX aux files, added `\label`/`\ref` coverage and `Hypercurious Lab` metadata to `paper/main.template.tex`, fixed `poster.py` Method B wording, updated 16 figures in `figures.py`, added per-cloud dynamic `rMax()` and exact initial radius to `docs/index.html`, reconciled all docs/reports/README and Hugging Face card, and added targeted regression tests. Zero content or visualizations removed (`scripts/check_content_preservation.py` passes).
- **Still pending (unchanged):** H6 steering (offline + Llama-3.1-8B intervention), optional Exp0b refit, model-inference colour controls, and hole-specific null.

**5 December 2026.** The README follows the study's writing specification in this order:
- a summary of the method, motivation, positive and negative findings, and novelty;
- a one-image overview;
- the architecture;
- the plain-language findings with all four animations;
- side-by-side scores for the method, baselines, controls and ablation;
- concrete inputs and outputs;
- an expert summary;
- the detailed results, methods, run matrix, usage, features, technologies and to-do list.

Everything is generated from `results/`:
- the new overview figure;
- the real-data input/output table;
- the synthetic examples table, which takes one seeded uniform draw per family among eligible clouds.

A first draft of the synthetic examples took the first eligible cloud per family. That always picked the smallest size bin, so the draft was replaced before publication. A new test (`test_readme_is_the_rendered_template`) fails when `README.md` diverges from `numbers.render(README.template.md, ...)` outside the `<!-- BEGIN:x -->` generated blocks, as happened after an earlier direct README edit. Later that day the README gained a poster of the whole study in the NeurIPS 2026 main-conference shape (140 × 90 cm, landscape), drawn with the overview's panel code. The pipeline diagram now reads its cloud counts from the results. No result changed. [README](../README.md#the-study-in-one-image) · [Poster](../README.md#the-study-as-a-neurips-poster) · [Format tests](../tests/test_readme_format.py)

**2 December 2026.** The README now shows all study figures inline, with the four animations together near the top. The preservation check verifies visibility in the rendered document and records the animation frame counts. [Animations](../README.md#animated-visualizations) · [Correction to the earlier check](reviews/2026-12-01-content-preservation.md#2-december-2026-correction-to-the-readme-visual-check)

**1 December 2026, follow-up.** A second comparison recovered the equal-family and equal-cloud scores on the same high-margin examples, the outlier cutoff sensitivity, and the adjusted void and subsampling results. It also clarified the two-stage steering protocol and the measurements in the cited intervention study. The publication check now follows existing measurements within individual explorer and result records. [Findings and evidence](reviews/2026-12-01-content-preservation.md#second-pass-through-the-results-and-methods)

**1 December 2026.** A comparison with the pre-audit publication identified missing material in the paper, experiment reports, dataset guide and literature reviews. The restored figures and explanations use the corrected November evidence. The explorer’s Method A button and the help links for four renamed result rows now point to their glossary entries. [Content review and reproduction command](reviews/2026-12-01-content-preservation.md) · [Results and schema comparison](../results/publication/content_preservation.json)

**26 November 2026.** The independent replay recovered the registered H1 decision. The [audit report](reviews/2026-11-26-scientific-audit.md) records the changes to H4 agreement, H5 eligibility, near-closure scoring, path certificates and calibration. The [study result tables](../results/science/) contain the current observations. Both steering phases remain untested.


The full synthetic replay completed in the working checkout. A Ripser worker aborted during the independent checkout's first attempt. The replay now writes complete batches atomically and caps simultaneous native workers. The [replication record](../results/science/reproduction.json) gives the table row counts and array shapes for the completed two-checkout comparison. The [clean-run logs](../logs/independent-replay-2026-11-26/) record the computational phases. [Batch implementation](../src/neurotopo/experiments/exp1_batches.py)

## Archived progress on 22 November 2026

The table in [plan.md](plan.md#status) records the status at that date.

**Done.** Every preregistered topology analysis (Exp0–Exp5), four independent audits (deviations D6, D8, D9, D14), two math fact-checks (D12, D13), the post hoc void and loop searches (D10, D11), the worked example, the paper, the explorer, and the results on Hugging Face. All of it uses stored activations; no model was run.

**Latest step (2026-11-22).** An independent audit of soundness, hypothesis evaluation, methods and citations, done without relying on the earlier audits: [reviews/independent-audit.md](reviews/independent-audit.md), deviation [D14](deviations.md).
- No preregistered verdict is wrong, and every document regenerates from `results/` without drift.
- **Negative result for a documented explanation:**
  - The claim: the ordinal concepts' top-10 loops are consistent with PCA artefacts of smooth or random-walk curves.
  - The test: a new post hoc control, with its decision rule committed before the run (`run.py audit4`).
  - The result: none of the 20 smooth-curve controls has such a loop, so that explanation is not supported. The source of those loops stays open.
- Corrected: the helix margin is the pitch (adjacent turns), not the end gap; the months' saddle-loop claim is hedged; Engels et al. did intervene on the circle angle; missing related work, attributions, the GUDHI licence scope and the persim role. 1 new test.

**Before that (2026-11-20).** An independent math fact-check: [reviews/math-fact-check-2.md](reviews/math-fact-check-2.md), deviation [D13](deviations.md).
- Every definition, theorem, statistic and citation was checked against its primary source. The core mathematics holds.
- Fixed: mis-citations (bottleneck implementation, Hatcher numbering, universal-null sample sizes, the assumptions of Bobrowski, Kahle & Skraba, helix Delaunay size, PCA horseshoes) and imprecise wording (the margin, the cyclic-order p, the DREiMac guarantee, general position); 1 new test.
- Reports, README and paper regenerated. No code path, number or preregistered verdict changed.
- Before that, the first fact-check ([reviews/math-fact-check.md](reviews/math-fact-check.md), [D12](deviations.md)) fixed the Method B invariants and the spindle-torus Betti numbers.

**In progress.** Nothing is running.

**Not done (postponed by the author or future work).** These are listed in [plan.md](plan.md#status) and the README to-do:
- steering (simulated and Llama-3.1-8B, preregistered as H6);
- colour controls with model inference;
- the optional Exp0b refit;
- a hole-specific loop test.

Llama steering, the colour controls and Exp0b need model inference, which waits for the author's go-ahead. Simulated steering and the hole-specific test need none; simulated steering is postponed by the author.
