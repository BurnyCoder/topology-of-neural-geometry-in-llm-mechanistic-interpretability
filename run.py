"""Entry point: run the pipeline phases in order (`uv run python run.py <phase> [<phase> ...]`).

Global context: each phase is one imported function from `neurotopo`; this file only wires them together.
`all` = fetch -> exp0 -> coords -> power -> power2 -> exp1 -> exp1outliers -> exp2 -> exp3 -> exp3posthoc -> exp4
-> exp5 -> audit -> audit3 -> audit4 -> toy -> voids -> loops -> science-nulls -> science-calibration
-> science-controls -> science-cycles -> science-benchmark -> science-cohorts -> science-decisions -> science-summary
-> report -> site -> pdf; `science` = `all` -> science-verify. Both need no GPU and no local files beyond the GitHub
clone (inputs come from the pinned Hugging Face dataset revision). exp6sim / exp6 (steering) are postponed and not
part of `all`. `publish-inputs` is maintainer-only (uploads the export of scripts/export_source_artifacts.py).
"""

from __future__ import annotations

import argparse
import importlib
from pathlib import Path

from neurotopo import config, log

# phase name -> (module, function); modules are imported lazily so `fetch` works before anything else.
PHASES = {
    "fetch": ("neurotopo.data.hub", "fetch"),
    "exp0": ("neurotopo.experiments.exp0_analytic", "run"),
    "coords": ("neurotopo.experiments.coords_check", "run"),
    "power": ("neurotopo.experiments.power", "run"),
    "power2": ("neurotopo.experiments.power", "run_v2"),
    "exp1": ("neurotopo.experiments.exp1_synthetic", "run"),
    "exp1outliers": ("neurotopo.experiments.exp1_synthetic", "outlier_check"),
    "exp2": ("neurotopo.experiments.exp2_invariants", "run"),
    "exp3": ("neurotopo.experiments.exp3_cyclic", "run"),
    "exp3posthoc": ("neurotopo.experiments.exp3_posthoc", "run"),
    "exp4": ("neurotopo.experiments.exp4_similarity", "run"),
    "exp5": ("neurotopo.experiments.exp5_robustness", "run"),
    "audit": ("neurotopo.experiments.exp7_audit", "run"),
    "audit3": ("neurotopo.experiments.exp8_null_specificity", "run"),
    "audit4": ("neurotopo.experiments.exp9_independent_audit", "run"),  # top-10 loops of smooth-curve controls (D14)
    "science-cohorts": ("neurotopo.science.cohorts", "run"),
    "science-verify": ("neurotopo.report.check_publication", "run"),
    "science-controls": ("neurotopo.science.cycles", "analytic_controls"),
    "science-decisions": ("neurotopo.science.hypotheses", "run"),
    "science-summary": ("neurotopo.science.synthesis", "run"),
    "science-real": ("neurotopo.science.hypotheses", "recompute_real"),
    "science-cycles": ("neurotopo.science.cycles", "run"),
    "science-benchmark": ("neurotopo.science.benchmark", "run"),
    "science-nulls": ("neurotopo.science.null_replay", "replay"),
    "science-calibration": ("neurotopo.science.null_replay", "calibration"),
    "toy": ("neurotopo.experiments.toy_example", "run"),             # worked example (docs/worked_example.md)
    "voids": ("neurotopo.experiments.void_search", "run"),           # every void scored; interesting ones (post hoc)
    "loops": ("neurotopo.experiments.loop_search", "run"),           # every loop scored; interesting ones (post hoc)
    "exp6sim": ("neurotopo.experiments.exp6_sim", "run"),
    "exp6": ("neurotopo.experiments.exp6_steering", "run"),
    "report": ("neurotopo.report.build", "run"),
    "site": ("neurotopo.report.site", "run"),
    "pdf": ("neurotopo.report.pdf", "run"),
    "publish": ("neurotopo.report.publish", "run"),
}
SCIENCE_CHECKS = ["science-nulls", "science-calibration", "science-controls", "science-cycles",
                  "science-benchmark", "science-cohorts", "science-decisions", "science-summary"]
# A clean checkout contains the archived comparison arrays. science-nulls always generates fresh draws.
ALL = ["fetch", "exp0", "coords", "power", "power2", "exp1", "exp1outliers", "exp2", "exp3", "exp3posthoc",
       "exp4", "exp5", "audit", "audit3", "audit4", "toy", "voids", "loops", *SCIENCE_CHECKS, "report", "site", "pdf"]
SCIENCE = [*ALL, "science-verify"]


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("phases", nargs="+", help=f"phases: {', '.join(PHASES)}, science, all, publish-inputs")
    ap.add_argument("--staging", default="data/source", help="export folder for publish-inputs")
    args = ap.parse_args(argv)
    phases = [p for ph in args.phases for p in ({"all": ALL, "science": SCIENCE}.get(ph, [ph]))]
    for ph in phases:
        log.setup(ph)
        if ph == "publish-inputs":
            from neurotopo.data.hub import publish_inputs
            sha = publish_inputs(config.ROOT / Path(args.staging))
            print(f"uploaded inputs; set hf.revision: {sha} in configs/base.yaml")
            continue
        module, fn = PHASES[ph]
        getattr(importlib.import_module(module), fn)()


if __name__ == "__main__":
    main()
