"""Hugging Face Hub I/O: fetch the pipeline inputs (pinned revision, SHA-256 checked) and publish them.

Global context: the analysis must be reproducible by anyone with GitHub + Hugging Face access only
(reports/plan.md, "Reproducibility"). The source project's local-only artefacts (raw activations, cached
synthetic clouds, regenerated ground-truth parameters, fitter predictions) are exported once by
scripts/export_source_artifacts.py and uploaded to the dataset repo under `inputs/`; `run.py fetch`
downloads exactly that revision and verifies every file against the manifest's SHA-256.
API: huggingface_hub HfApi.upload_folder / snapshot_download
(https://huggingface.co/docs/huggingface_hub/guides/upload, https://huggingface.co/docs/huggingface_hub/guides/download).
"""

from __future__ import annotations

import hashlib
import json
import logging
from pathlib import Path

from huggingface_hub import HfApi, snapshot_download

from neurotopo import config

log = logging.getLogger(__name__)


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def verify(folder: Path) -> int:
    """Check every file listed in folder/manifest.json against its SHA-256; returns the number checked."""
    with open(folder / "manifest.json", encoding="utf-8") as f:
        manifest = json.load(f)
    bad = [name for name, meta in manifest["files"].items() if _sha256(folder / name) != meta["sha256"]]
    if bad:
        raise RuntimeError(f"SHA-256 mismatch for {len(bad)} input files, e.g. {bad[:3]}")
    return len(manifest["files"])


def fetch() -> Path:
    """Download inputs/ of the pinned dataset revision into paths.inputs and verify the hashes."""
    cfg = config.load()
    target = config.path("inputs")                          # data/hf/inputs
    if (target / "manifest.json").exists():
        try:
            n = verify(target)
            log.info("inputs already present and verified (%d files) in %s", n, target)
            return target
        except (RuntimeError, FileNotFoundError) as exc:
            log.warning("re-downloading inputs: %s", exc)
    snapshot_download(repo_id=cfg["hf"]["dataset"], repo_type="dataset", revision=cfg["hf"]["revision"],
                      allow_patterns=["inputs/*", "inputs/**/*"], local_dir=str(target.parent))
    n = verify(target)
    log.info("fetched and verified %d input files from %s@%s", n, cfg["hf"]["dataset"], cfg["hf"]["revision"])
    return target


DATASET_CARD = """---
license: mit
tags:
- interpretability
- topological-data-analysis
- persistent-homology
- neural-geometry
pretty_name: Topology of neural geometry - inputs and results
---

# Topology of neural geometry: inputs and results

Data for [topology-of-neural-geometry-in-llm-mechanistic-interpretability](https://github.com/BurnyCoder/topology-of-neural-geometry-in-llm-mechanistic-interpretability)
([interactive explorer](https://burnycoder.github.io/topology-of-neural-geometry-in-llm-mechanistic-interpretability/) ·
[Hugging Face collection](https://huggingface.co/collections/{collection})):
catalog topology of fitted shapes, persistent homology of samples projected onto their first three principal components, and a test of whether
semantically cyclic concepts (weekdays, months, residues mod 113) travel around a hole.

## `inputs/` (exported once from the source project, commit `{commit}`)

Source project: [shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability](https://github.com/BurnyCoder/shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability)
([model](https://huggingface.co/BurnyCoder/neurogeom-shape-fitter-main-s0)). Exported with
`scripts/export_source_artifacts.py`; every file's SHA-256 is in `inputs/manifest.json`.

- `real/<id>.npz` and `real/extract_status.json`: raw activation (or weight) matrices `X` (N x D), `labels`, `meta` (JSON) for the 44 datasets
  (GPT-2, Llama-3.1-8B, Pythia-410m, a grokked modular-addition transformer, toy models of superposition,
  random-init and ordinal-process controls).
- `synth/test_cells.npz`, `synth/val_cells.npz`: the source's fixed synthetic test set (39,000 clouds) and
  validation stream (1,560 clouds), ragged (`points`, `offsets`, dense ground truth `gt_points`, `gt_offsets`,
  `family`, `sigma`, `n`, `embed_dim`, `n_bin`, `noise_bin`, `idx`).
- `synth/*_gt_params.jsonl`: ground-truth shape parameters per synthetic cloud (source `describe()` format,
  normalised frame), regenerated on CUDA with the source generator; the regenerated clouds equal the cached
  ones exactly (max |difference| = {diff}).
- `synth/per_sample.csv`, `synth/probs.npz`, `synth/meta.json`: the source fitter's predictions per test cloud.

## `results/`, `reports/reviews/`, `paper.pdf`, `summary.md`, `logs/` (uploaded by `run.py publish`)

- `results/<phase>/`: machine-readable outputs of every analysis phase. Experiment `env.json` records contain
  package versions and commit information where available.
  - `science`: independent audit of hypotheses, generator targets, flagged-cloud cohorts, null calibration and interval representatives.
    [26 Nov 2026 audit report](https://github.com/BurnyCoder/topology-of-neural-geometry-in-llm-mechanistic-interpretability/blob/main/reports/reviews/2026-11-26-scientific-audit.md) ·
    [6 Dec 2026 independent audit](https://github.com/BurnyCoder/topology-of-neural-geometry-in-llm-mechanistic-interpretability/blob/main/reports/reviews/2026-12-06-independent-audit.md) ·
    [Claim ledger](https://huggingface.co/datasets/{repo}/blob/main/results/science/claims.csv).
  - `exp0`: catalog topology of the fitted shapes and synthetic targets;
  - `coords`: positions of the labelled points on their fitted shapes;
  - `power`: validation tuning and power simulations;
  - `exp1`: comparison of Betti estimators against the registered catalog, including `outliers.json`;
  - `exp2`: persistent homology of the 44 clouds;
  - `exp3` and `exp3_posthoc`: registered cyclic hypothesis tests and relaxed-range post hoc coordinates (deviation D5);
  - `exp4`: topological similarity;
  - `exp5`: robustness checks;
  - `exp7_audit`: post hoc checks of the second audit (colour RGB baseline, loop localisation, closure ratio,
    PCA gaps, size-matched stability, power CIs; deviation D8);
  - `exp8_audit3`: post hoc checks of the third audit (is the loop test specific to holes? synthetic sensitivity
    and false-loop rates, cluster-centre null on hole-free centres, centre loops, dense-check tori; deviation D9);
  - `exp9_audit4`: top-10-PC loop test on the 20 smooth-curve controls (deviation D14);
  - `toy`: worked 7-concept toy cloud behind `docs/worked_example.md`;
  - `loops` and `voids`: exploratory loop and void gallery searches across all 44 clouds (deviations D10–D11);
  - `publication`: content-preservation comparison against the pre-audit baseline (`content_preservation.json`);
  - `nulls/`: cached Monte Carlo null distributions;
  - `science/reproduction.json`: numerical comparison with the independent clean checkout for the November audit. `replication.json` records an earlier replay.
- [Paper](https://huggingface.co/datasets/{repo}/resolve/main/paper.pdf) and [experiment summary](https://huggingface.co/datasets/{repo}/blob/main/summary.md), with fitted examples, control comparisons and projection checks. The `logs/` directory contains the timestamped runs.
- The [content review](https://huggingface.co/datasets/{repo}/blob/main/reports/reviews/2026-12-01-content-preservation.md) records which parts of the publication were restored, and the [6 December 2026 independent audit](https://huggingface.co/datasets/{repo}/blob/main/reports/reviews/2026-12-06-independent-audit.md) records the subsequent code, statistical, visual, UI and documentation fixes (deviation D16). The [machine-readable comparison](https://huggingface.co/datasets/{repo}/blob/main/results/publication/content_preservation.json) checks the earlier figures, citations, individual records and explorer measurements. The follow-up also gives [high-margin scores under both weighting schemes](https://github.com/BurnyCoder/topology-of-neural-geometry-in-llm-mechanistic-interpretability/blob/main/reports/exp1_synthetic.md#which-changes-affect-performance) and [nominal and adjusted tests for each dataset](https://github.com/BurnyCoder/topology-of-neural-geometry-in-llm-mechanistic-interpretability/blob/main/reports/findings_per_dataset.md).

Use `uv run --frozen python run.py science` for the full CPU pipeline and audit verification, or `uv run --frozen python run.py report site pdf` to rebuild published displays from existing results.
{audit_section}
## Licences

Code of both projects: MIT. Activations derived from Llama-3.1-8B are subject to the
[Llama 3.1 Community License](https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE);
[GPT-2 licence](https://github.com/openai/gpt-2/blob/master/LICENSE) (MIT), [Pythia model card](https://huggingface.co/EleutherAI/pythia-410m) (Apache-2.0).
Upstream prompt/text corpora used by the source extraction include [NeelNanda/pile-10k](https://huggingface.co/datasets/NeelNanda/pile-10k) (MIT) and [Geometry of Truth (`saprmarks/geometry-of-truth`)](https://github.com/saprmarks/geometry-of-truth) (MIT).
"""


def dataset_card(manifest: dict, include_results: bool = True) -> str:
    """The dataset card (README.md of the dataset repo), filled from an inputs manifest."""
    cfg = config.load()
    repo = cfg["hf"]["dataset"]
    collection = cfg["hf"]["collection"]
    audit_section = ""
    if include_results and (config.path("results") / "science/summary.json").exists():
        from neurotopo.report.science import scalars
        a = scalars()
        audit_section = (
            f"\n## Independent audits (26 November & 6 December 2026)\n\n"
            f"Neither method passes the complete H1 rule on any primary dataset. H6 steering is untested. "
            f"Full-vector agreement is {a['sci.h4_full']}/{a['sci.n_real']}. The corrected false-positive count is "
            f"{a['sci.fpr.all.flag.hits']}/{a['sci.fpr.all.flag.n']} among flagged eligible clouds. "
            f"The persistence-versus-family ranking reverses for arcs and caps with unrounded-domain labels. "
            f"The 6 December 2026 independent audit confirmed all preregistered verdicts and fixed exploratory/post hoc "
            f"code, visual, UI and documentation bugs (Deviation D16). "
            f"[Audit results](https://huggingface.co/datasets/{repo}/tree/main/results/science)\n"
        )
    return DATASET_CARD.format(
        commit=manifest["source_commit"][:7],
        diff=manifest["test_params"]["max_abs_diff_vs_cache"],
        repo=repo,
        collection=collection,
        audit_section=audit_section,
    )


def publish_inputs(staging: Path) -> str:
    """Upload a staged export folder to inputs/ of the dataset repo; returns the new commit SHA."""
    cfg = config.load()
    repo = cfg["hf"]["dataset"]
    api = HfApi()
    api.create_repo(repo, repo_type="dataset", private=False, exist_ok=True)
    with open(staging / "manifest.json", encoding="utf-8") as f:
        man = json.load(f)
    card = dataset_card(man, include_results=False)
    api.upload_file(path_or_fileobj=card.encode(), path_in_repo="README.md", repo_id=repo, repo_type="dataset",
                    commit_message="Dataset card")
    info = api.upload_folder(folder_path=str(staging), path_in_repo="inputs", repo_id=repo, repo_type="dataset",
                             commit_message=f"Inputs exported from shape-fitting {man['source_commit'][:7]}")
    try:
        api.add_collection_item(cfg["hf"]["collection"], item_id=repo, item_type="dataset", exists_ok=True)
    except Exception as exc:                                  # the collection may be missing or renamed
        log.warning("could not add %s to collection %s: %s", repo, cfg["hf"]["collection"], exc)
    log.info("uploaded inputs to %s at commit %s", repo, info.oid)
    return info.oid
