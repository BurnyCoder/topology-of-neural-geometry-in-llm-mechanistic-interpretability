"""Compare the publication's current files, figure citations and result schemas with its pre-audit Git tree."""
import argparse
from html.parser import HTMLParser
import io
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
import numpy as np
import pandas as pd
from PIL import Image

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


class ReadmeVisuals(HTMLParser):
    """Collect rendered images and Mermaid diagrams a reader can reach by scrolling the README."""
    def __init__(self):
        super().__init__()
        self.expanded = []
        self.images = set()
        self.mermaid = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "details":
            # https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections
            self.expanded.append("open" in attrs)
        elif all(self.expanded):
            if tag == "img" and attrs.get("src"):
                src = urlsplit(attrs["src"])
                if not src.scheme and not src.netloc:
                    self.images.add(unquote(src.path).removeprefix("./"))
            elif tag == "code" and "language-mermaid" in attrs.get("class", "").split():
                self.mermaid += 1

    def handle_endtag(self, tag):
        if tag == "details" and self.expanded:
            self.expanded.pop()


def readme_visuals(markdown):
    # Rendering distinguishes an image from a link, comment or literal Markdown example.
    # https://markdown-it-py.readthedocs.io/en/latest/using.html
    view = ReadmeVisuals()
    view.feed(MarkdownIt("commonmark", {"html": True}).enable("table").render(markdown))
    view.close()
    return view


def check_readme_visuals(root):
    folder = root / "docs/figures"
    image_types = {".png", ".gif", ".svg", ".jpg", ".jpeg", ".webp", ".apng", ".avif"}
    figures = sorted(p.relative_to(root).as_posix() for p in folder.iterdir() if p.suffix.lower() in image_types)
    mermaid_counts = {}
    for name in ("README.template.md", "README.md"):
        view = readme_visuals((root / name).read_text(encoding="utf-8"))
        required(figures, view.images, f"Visible figures in {name}")
        if not view.mermaid:
            raise ValueError(f"{name} lost its visible architecture diagram")
        mermaid_counts[name] = view.mermaid
    if mermaid_counts["README.template.md"] != mermaid_counts["README.md"]:
        raise ValueError(f"Mermaid count mismatch: {mermaid_counts}")

    frames = {}
    for path in figures:
        if path.lower().endswith(".gif"):
            with Image.open(root / path) as gif:
                if not gif.is_animated:
                    raise ValueError(f"{path} lost its animation")
                frames[path] = gif.n_frames
    return {"readme_visible_figure_files": figures, "readme_animated_gif_frames": frames,
            "readme_visible_mermaid_diagrams": mermaid_counts["README.md"]}


def check_records(before, after, path):
    """Follow individual observations. A field in one record cannot stand in for the same field in another."""
    if before == after or before is None:
        return
    if isinstance(before, dict):
        if not isinstance(after, dict):
            raise ValueError(f"{path} lost its record")
        required(before, after, path)
        for key, value in before.items():
            check_records(value, after[key], f"{path}.{key}")
    elif isinstance(before, list):
        if not isinstance(after, list) or len(after) < len(before):
            raise ValueError(f"{path} lost observations")
        if before and all(isinstance(item, dict) and "id" in item for item in before):
            # The same dataset can occur once per rank, method, coordinate and semantic ordering.
            fields = [key for key in ("id", "k", "method", "coordinate", "variable") if all(key in item for item in before)]
            def index(records):
                if not all(isinstance(item, dict) and all(key in item for key in fields) for item in records):
                    raise ValueError(f"{path} lost an observation identifier")
                keyed = {tuple(item[key] for key in fields): item for item in records}
                if len(keyed) != len(records):
                    raise ValueError(f"{path} has duplicate observations on {fields}")
                return keyed
            previous, current = index(before), index(after)
            required(previous, current, path)
            for key, item in previous.items():
                check_records(item, current[key], f"{path}[{key}]")
        else:
            for index, (old, new) in enumerate(zip(before, after)):
                check_records(old, new, f"{path}[{index}]")
    elif after is None or isinstance(after, (dict, list)) or (isinstance(after, str) and before != "" and not after.strip()):
        raise ValueError(f"{path} lost a previously reported value")


EXPLORER_ROW_NAMES = {
    "Betti (b0,b1,b2)": "Scale-specific filtered counts",
    "Euler characteristic": "Euler characteristic (A) / alternating filtered counts (B)",
    "genus": "genus (A) / surface-conditional value (B)",
}


def check_explorer_table(before, after, path):
    """Track the original scale-specific measurements separately from the subsequently added H4 row."""
    current = {label: (a, b) for label, a, b in after}
    if len(current) != len(after):
        raise ValueError(f"{path} has duplicate measurement labels")
    for label, a, b in before:
        target = label if label in current else EXPLORER_ROW_NAMES.get(label)
        if current.get(target) != (a, b):
            raise ValueError(f"{path} lost the displayed measurements for {label}")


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

    tables, arrays, shapes = {}, {}, {}
    result_json = explorer_json = mapped_tables = mapped_rows = 0
    for name in sorted(changed):
        if not name.startswith(("results/", "docs/data/")):
            continue
        if name.endswith(".json"):
            before, after = json.loads(old(name)), json.loads((ROOT / name).read_bytes())
            if name.startswith("docs/data/") and isinstance(before, dict) and "rows" in before:
                previous_rows = before.pop("rows")
                check_explorer_table(previous_rows, after.pop("rows"), name)
                mapped_tables += 1
                mapped_rows += len(previous_rows)
            check_records(before, after, name)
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
            key_cols = None
            for cand in (("sample_id",), ("id",), ("Unnamed: 0",), ("id", "k"), ("id", "variable"),
                         ("source", "family", "id")):
                if all(c in before.columns for c in cand):
                    idx_b = before.set_index(list(cand)).index
                    if idx_b.is_unique:
                        key_cols = list(cand)
                        break
            old_columns = len(before.columns)
            if key_cols:
                before = before.set_index(key_cols).sort_index()
                after = after.set_index(key_cols).sort_index()
                if not after.index.is_unique:
                    raise ValueError(f"{name} has duplicate values in {key_cols}")
                pd.testing.assert_index_equal(before.index, after.index)
            elif "id" in before.columns:
                raise ValueError(f"{name} has duplicate values in id and no unique compound key")
            present = before.notna()
            if (present & after[before.columns].isna()).any().any():
                raise ValueError(f"{name} lost a previously populated measurement")
            tables[name] = {"rows": len(before), "previous_columns": old_columns,
                            "identity_column": key_cols[0] if key_cols and len(key_cols) == 1 else key_cols,
                            "previous_populated_cells_excluding_identity": int(present.sum().sum())}
        elif name.endswith(".npz"):
            with np.load(io.BytesIO(old(name)), allow_pickle=False) as before, np.load(ROOT / name, allow_pickle=False) as after:
                required(before.files, after.files, name)
                shapes[name] = {}
                for key in before.files:
                    previous, current = before[key], after[key]
                    if previous.shape != current.shape or np.any(np.isfinite(previous) & ~np.isfinite(current)):
                        raise ValueError(f"{name}:{key} lost coordinates")
                    shapes[name][key] = list(previous.shape)
                arrays[name] = len(before.files)

    return {"baseline": baseline, "baseline_paths_present": len(old_names), "baseline_markdown_files": len(markdown),
            "baseline_markdown_image_targets_by_file": image_count, "original_readme_anchors_retained": len(old_anchors),
            "original_paper_figures_retained": len(previous_figures), "current_paper_figures": len(current_figures),
            "original_paper_citations_retained": len(previous_citations), "current_paper_citations": len(current_citations),
            "changed_existing_result_json_checked": result_json, "changed_existing_explorer_json_checked": explorer_json,
            "explorer_tables_checked_by_row_meaning": mapped_tables, "original_explorer_rows_verified": mapped_rows,
            "json_checked_per_record": True,
            "changed_existing_tables": tables, "changed_existing_arrays": arrays, "existing_array_shapes": shapes,
            **check_readme_visuals(ROOT)}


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
