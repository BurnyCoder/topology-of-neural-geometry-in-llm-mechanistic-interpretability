"""Compare the publication's current files, figure citations and result schemas with its pre-audit Git tree."""
import argparse
import io
import json
from pathlib import Path
import re
import subprocess

import numpy as np
import pandas as pd

from neurotopo import config

BASE = "880e7a353c2172f019ef449cc0ff3666a39955b3"
ROOT = config.ROOT
TEX_FIGURE = re.compile(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}")
TEX_CITATION = re.compile(r"\\cite[a-z]*\s*(?:\[[^]]*\]\s*)*\{([^}]+)\}")
MARKDOWN_IMAGE = re.compile(r"""!\[[^]\n]*\]\(([^ )]+)|<img\b[^>]*?\bsrc=["']([^"']+)""", re.I)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def required(previous, current, name):
    """Report precisely which older identifiers went missing."""
    lost = set(previous) - set(current)
    if lost:
        raise ValueError(f"{name} lost {sorted(lost)}")


def citations(tex):
    return {key.strip() for group in TEX_CITATION.findall(tex) for key in group.split(",")}


def readme_anchors(markdown):
    """The historical README uses unique plain-text headings. Include explicit aliases for renamed sections."""
    headings = re.findall(r"^#{1,6}\s+(.+)$", markdown, re.MULTILINE)
    anchors = {re.sub(r"[^\w -]", "", heading.strip().lower()).replace(" ", "-") for heading in headings}
    anchors.update(re.findall(r'<a\s+(?:name|id)="([^"]+)"', markdown))
    return anchors


def image_targets(markdown):
    return {a or b for a, b in MARKDOWN_IMAGE.findall(markdown)}


def json_fields(value):
    """Collect dictionary field paths, including fields in lists of records and nested lists."""
    fields = set()
    if isinstance(value, dict):
        for key, child in value.items():
            fields.add((key,))
            fields.update((key, *path) for path in json_fields(child))
    elif isinstance(value, list):
        for child in value:
            if isinstance(child, (dict, list)):
                fields.update(json_fields(child))
    return fields


def check(baseline):
    old_names = set(git("ls-tree", "-r", "--name-only", "-z", baseline).decode().split("\0")) - {""}
    current_names = set(git("ls-files", "-z").decode().split("\0"))
    required(old_names, current_names, "tracked paths")
    required(old_names, (p for p in old_names if (ROOT / p).exists()), "files on disk")
    changed = set(git("diff", "--name-only", "-z", baseline, "--").decode().split("\0")) & old_names

    def old(path):
        return git("show", f"{baseline}:{path}")

    markdown = sorted(p for p in old_names if p.endswith(".md") and "templates/" not in p and ".template." not in p)
    image_count = 0
    for name in markdown:
        current = image_targets((ROOT / name).read_text(encoding="utf-8-sig"))
        previous = image_targets(old(name).decode("utf-8-sig")) if name in changed else current
        required(previous, current, name)
        image_count += len(previous)

    old_anchors = readme_anchors(old("README.md").decode())
    required(old_anchors, readme_anchors((ROOT / "README.md").read_text(encoding="utf-8")), "README navigation")

    paper = "paper/main.tex"
    old_paper = old(paper).decode()
    new_paper = (ROOT / paper).read_text(encoding="utf-8")
    previous_figures, current_figures = set(TEX_FIGURE.findall(old_paper)), set(TEX_FIGURE.findall(new_paper))
    required(previous_figures, current_figures, "manuscript figures")
    previous_citations, current_citations = citations(old_paper), citations(new_paper)
    required(previous_citations, current_citations, "manuscript citations")

    tables, arrays, result_json, explorer_json = {}, {}, 0, 0
    for name in sorted(changed):
        if not name.startswith(("results/", "docs/data/")):
            continue
        if name.endswith(".json"):
            required(json_fields(json.loads(old(name))), json_fields(json.loads((ROOT / name).read_bytes())), name)
            if name.startswith("docs/data/"):
                explorer_json += 1
            else:
                result_json += 1
        elif name.endswith((".csv", ".csv.gz")):
            compression = "gzip" if name.endswith(".gz") else None
            before = pd.read_csv(io.BytesIO(old(name)), compression=compression, low_memory=False)
            after = pd.read_csv(ROOT / name, compression=compression, low_memory=False)
            required(before.columns, after.columns, name)
            if len(before) != len(after):
                raise ValueError(f"{name} row count changed from {len(before)} to {len(after)}")
            key = next((k for k in ("sample_id", "id", "Unnamed: 0") if k in before.columns), None)
            if key:
                pd.testing.assert_series_equal(before[key].value_counts().sort_index(), after[key].value_counts().sort_index())
            tables[name] = {"rows": len(before), "previous_columns": len(before.columns), "identity_column": key}
        elif name.endswith(".npz"):
            with np.load(io.BytesIO(old(name)), allow_pickle=False) as before, np.load(ROOT / name, allow_pickle=False) as after:
                required(before.files, after.files, name)
                arrays[name] = len(before.files)

    return {"baseline": baseline, "baseline_paths_present": len(old_names), "baseline_markdown_files": len(markdown),
            "baseline_markdown_image_targets_by_file": image_count, "original_readme_anchors_retained": len(old_anchors),
            "original_paper_figures_retained": len(previous_figures), "current_paper_figures": len(current_figures),
            "original_paper_citations_retained": len(previous_citations), "current_paper_citations": len(current_citations),
            "changed_existing_result_json_checked": result_json, "changed_existing_explorer_json_checked": explorer_json,
            "changed_existing_tables": tables, "changed_existing_arrays": arrays}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", default=BASE)
    parser.add_argument("--output", type=Path, help="also save the JSON report at this path")
    args = parser.parse_args()
    report = json.dumps(check(args.baseline), indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(exist_ok=True, parents=True)
        args.output.write_text(report, encoding="utf-8", newline="\n")
    print(report, end="")
