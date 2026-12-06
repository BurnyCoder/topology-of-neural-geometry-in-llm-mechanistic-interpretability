# Exp6: steering around topologically detected holes (primary hypothesis H6, postponed)

Registered 15 November 2026. **Both stages of H6 are untested.** The author postponed the decoder simulation and model intervention. The register gives the planned role of each dataset and leaves the unmeasured endpoints empty. [Amendment A2](preregistration.md#amendment-a2-2026-11-15-the-primary-hypothesis-is-the-steering-hypothesis) · [Dated evidence](../results/science/chronology.json) · [Dataset register](../results/science/h6_datasets.csv)

## Hypothesis (amendment A2)

Whenever topology detects a hole in a concept cloud, moving the concept token's activation around the loop that encircles the hole makes the answer go around the concept's semantic cycle exactly once. This is inspired by manifold steering ([Wurgaft et al. 2026](https://arxiv.org/abs/2605.05115); [Goodfire](https://www.goodfire.com/research/manifold-steering)).

## Registered paths and comparisons

- **Loops:**
  - B: fit-free, the θ_B-binned periodic cubic spline (`steering/loops.py`);
  - A: the fitted axis circle;
  - linear chord path through concept centroids;
  - random loops of the same radius in random planes of the top-10 PC space.
- **Displacement:** h(Δ) = h + (γ(φ + Δ) − γ(φ)) · basisᵀ.
- **Step 1, simulated steering** (`steering/offline.py`, `experiments/exp6_sim.py`): cross-validated nearest-centroid decoders and phase probes trained on the other prompts' stored activations. Postponed by the author, deviation D4.
- **Step 2, model steering** (`steering/models.py`, `tasks.py`, `experiments/exp6_steering.py`):
  - a forward hook on `model.model.layers[layer - 1]` (whose output is `hidden_states[layer]`) of `meta-llama/Llama-3.1-8B` in bf16;
  - readouts over day, month and colour words;
  - the grokked modular-addition model, retrained with the source's recipe.
- **Decision per dataset.** Compare mean alignment over prompts with random loops of matched centre and radius, using 100 random loops offline or 20 in the model. The observed loop must attain p < 0.05 and unit absolute winding on at least half the prompts. The third criterion differs by stage. Offline, at least half of steered steps on average must fall within the specified training-centroid radius. In the model, mean probability mass on the designated vocabulary must reach 0.5. The initial and memorised modular-addition checkpoints are model-phase controls. [Registered decision rules](preregistration.md) · [Offline folds and proximity rule](../src/neurotopo/steering/offline.py) · [Model intervention and readouts](../src/neurotopo/experiments/exp6_steering.py)

The offline folds hold out a prompt offset for weekdays or months, a time of day for days with times, or a saturation–lightness pair for hues. For modular residues the readout is a leave-one-point-out phase probe at the selected frequency. Each remaining class has a single training point, so its distance to its own centroid is zero. The resulting registered 95th-percentile radius is zero. An offline pass would measure a decoder's response to a displacement of stored activations. A causal output test requires running the model. [Residue implementation](../src/neurotopo/experiments/exp6_sim.py) · [Outcome definitions](../src/neurotopo/steering/metrics.py)

## Which observations enter the proposed test?

The eligibility gate is the nominal 3D alpha loop test in H1-B(a). A dataset can enter even when it fails another part of H1 or lacks the strict circular coordinate needed to construct the B path. The amendment also calls for descriptive comparisons on other datasets with concept structure. [Preregistered cohorts](preregistration.md) · [Eligibility and roles for each export](../results/science/h6_datasets.csv)

- **Months and days with times** pass the detection gate. Months lack a strict 3D coordinate. The monthly traversal uses the exploratory relaxed setting. For days with times the selected alpha loop lies within one day, and the relaxed Rips interval occupies a different range of scales. [Coordinates](../results/exp3/method_b.json) · [Range and localisation checks](exp7_audit.md)
- **Modular residues and hues** each have a strict 3D coordinate with unit winding in their respective frequency-reordered and hue sequences. Residues lose the coordinate in ten PCs. The reported ten-PC hue traversal uses the relaxed setting, and the stimulus RGB values already exhibit hue ordering. [Strict and exploratory traversals](exp3_cyclic.md) · [RGB control](exp7_audit.md)
- **Weekdays** fail the 3D alpha loop gate. Their fitted helix azimuth still follows weekday order. The model design includes weekdays as a designated task. [Fitted coordinate](coords_check.md) · [Model task register](../results/science/h6_datasets.csv)
- **Ordinal and control sets** serve as comparisons. None of the designated ordinal clouds passes the nominal 3D loop gate. The initial modular-addition checkpoint does pass it. The model phase includes both that checkpoint and the memorised checkpoint. These observations establish which comparisons were planned. Their steerability is unknown. [Per-dataset tests](findings_per_dataset.md) · [Checkpoint roles and missing endpoints](../results/science/h6_datasets.csv)

Wurgaft et al. intervened along paths between concept centroids and measured the distance of the resulting output distributions from a fitted behavioural manifold. H6 instead specifies how often the *decoded phase winds once around a full loop*, with separate proximity or vocabulary requirements. The two studies ask related questions with different endpoints. [Wurgaft et al., §3.2 and Appendix A.7](https://arxiv.org/html/2605.05115v1) · [Literature comparison](literature-review.md)
