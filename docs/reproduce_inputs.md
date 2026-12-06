# Reproducing the pipeline inputs from scratch

The normal route needs no GPU and no local files beyond a GitHub clone. `uv run python run.py fetch` downloads `inputs/` of the Hugging Face dataset [BurnyCoder/topology-of-neural-geometry](https://huggingface.co/datasets/BurnyCoder/topology-of-neural-geometry) at the revision pinned in `configs/base.yaml`, and checks every file against `inputs/manifest.json` (SHA-256).

## Repeat the scientific audit

In a fresh recursive checkout of the release revision, install the locked environment and run the observational analysis. The paper build also requires LaTeX. The command fetches the pinned inputs, recomputes the statistics, rebuilds the public outputs and checks them against the result tables. [Audit entry point](../run.py)

```bash
uv sync --frozen
uv run --frozen python run.py science
```

To test an independent reproduction, keep the release checkout and run the commands above in a second checkout of the same revision with its own local data directory. From the release checkout, run the command below with the path to the completed second checkout. It writes a new record after comparing the numerical tables, structured results, persistence scores and circular coordinates. The record includes tolerances, array shapes, row counts, source revision, input-manifest digest and hashes of the verified figures and PDF text. An available Poppler installation also enables a page-by-page image comparison. The copy distributed with the release records the November 2026 audit. [Comparison code](../src/neurotopo/report/check_publication.py) · [Release comparison](../results/science/reproduction.json)

```bash
uv run --frozen python -m neurotopo.report.check_publication --replica PATH_TO_SECOND_CHECKOUT
```

The following sections describe how to regenerate the inputs themselves from their upstream sources.

## What the inputs are

| File | Produced by | In the source repo's git? |
|---|---|---|
| `real/<id>.npz` (44 raw activation / weight matrices) | source `run.py extract-real` (GPT-2, Llama-3.1-8B in bf16, Pythia-410m, the grokking model, toy models) | no (`data_cache/` is gitignored) |
| `real/extract_status.json` (1 extraction log, completing the 52 manifest files) | source `run.py extract-real` | no |
| `synth/test_cells.npz`, `synth/val_cells.npz` | source `build_test_set` (seed streams `test` and `val`, `data_seed` 0) | no |
| `synth/*_gt_params.jsonl` | `scripts/export_source_artifacts.py`, re-running the source generator on CUDA | no; regenerated |
| `synth/per_sample.csv`, `probs.npz`, `meta.json` | source `run.py eval-synth` with the checkpoint [BurnyCoder/neurogeom-shape-fitter-main-s0](https://huggingface.co/BurnyCoder/neurogeom-shape-fitter-main-s0) | no |
| viz JSON, `real_results.json` | source `run.py eval-real` | **yes** (read from the submodule) |

## Steps (needs an NVIDIA GPU and access to the gated meta-llama/Llama-3.1-8B)

```bash
git clone --recursive https://github.com/BurnyCoder/topology-of-neural-geometry-in-llm-mechanistic-interpretability.git
```

```bash
cd topology-of-neural-geometry-in-llm-mechanistic-interpretability/external/shape-fitting && uv sync
```

Download the source checkpoint into `checkpoints/main_s0/final.pt`:

```bash
uv run hf download BurnyCoder/neurogeom-shape-fitter-main-s0 final.pt --local-dir checkpoints/main_s0
```

Re-run the source phases that produce the inputs (several GPU hours; see the source README):

```bash
uv run python run.py extract-real eval-synth --config main.yaml
```

Export the inputs from the topology repository's root, using the source venv's interpreter:

POSIX (Linux / macOS / WSL):

```bash
cd ../.. && external/shape-fitting/.venv/bin/python -I scripts/export_source_artifacts.py --source-dir external/shape-fitting --out data/source
```

Windows PowerShell:

```powershell
Set-Location ../..; external\shape-fitting\.venv\Scripts\python.exe -I scripts/export_source_artifacts.py --source-dir external/shape-fitting --out data/source
```

**Expected results:**
- The regenerated synthetic clouds equal the cached ones bit for bit on CUDA. The manifest records `max_abs_diff_vs_cache = 0.0` for the 39,000 test and 1,560 validation clouds.
- The CPU random generator differs from the CUDA one, so regeneration must run on CUDA.
- Raw activations re-extracted on other hardware can differ in the last bits (bf16 kernels). Compare them with the published files by value, not by hash.
