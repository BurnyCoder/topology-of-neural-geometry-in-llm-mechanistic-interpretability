"""README format guards: the README is the rendered template, its sections follow the required order, and the
generated example tables, overview figure and poster follow their stated rules.

Global context: README.md is rendered from README.template.md by `run.py report` (report/build.py:render_templates
fills the {{key}} numbers, then replace_block fills the <!-- BEGIN:x --> tables). A direct edit of README.md is
lost at the next rebuild, so the first test fails until the template carries the same text. The section order
follows the README part of the study's writing specification (summary, one-image overview, poster, architecture,
visuals, side-by-side scores, concrete inputs and outputs, layman and expert explanations, details, methodology,
run matrix, usage, features, technologies, to-do).
"""
import re

import matplotlib
import pandas as pd
import pytest

from neurotopo import config

ROOT = config.ROOT
# One generated block, e.g. <!-- BEGIN:exp1 --> ... <!-- END:exp1 -->; \1 makes BEGIN and END name the same key.
BLOCK = re.compile(r"<!-- BEGIN:(\w+) -->.*?<!-- END:\1 -->", re.S)

# Headings that must appear, in this order (other headings may sit between them).
SECTIONS = ["The study in one image", "The study as a NeurIPS poster", "Architecture", "What we found, in plain words",
            "Animated visualizations", "Side-by-side: method, baselines, controls and ablations",
            "Concrete inputs and outputs", "In expert terms", "Findings in the measured projections", "Synthetic benchmark", "How the methods work",
            "Run matrix", "Reproduce the results", "What happens when you run it", "Features", "Technologies",
            "Repository layout and tools", "Evidence and remaining questions", "To do", "License"]
# Labelled paragraphs of the summary above the first section, in this order.
SUMMARY = ["**What it is.**", "**How it works.**", "**Motivation.**", "**The question here.**",
           "**What works and what doesn't.**", "**Novelty.**"]


def _readme() -> str:
    return (ROOT / "README.md").read_text(encoding="utf-8")


def _without_blocks(text: str) -> str:
    """Replace each generated block's content by its key, so template and README compare outside the blocks."""
    return BLOCK.sub(lambda m: m.group(1), text)


def test_readme_is_the_rendered_template():
    from neurotopo.report import numbers

    rendered = numbers.render((ROOT / "README.template.md").read_text(encoding="utf-8"), numbers.collect())
    assert _without_blocks(rendered) == _without_blocks(_readme())


def test_readme_sections_follow_the_required_order():
    text = _readme()
    headings = re.findall(r"^#{2,4} (.+)$", text, re.MULTILINE)
    positions = [headings.index(h) for h in SECTIONS]            # ValueError names a missing section
    assert positions == sorted(positions)
    summary = text[:text.index("\n## ")]
    places = [summary.index(label) for label in SUMMARY]
    assert places == sorted(places)


def test_synthetic_examples_follow_the_stated_rule():
    from neurotopo.experiments import exp1_synthetic as e
    from neurotopo.report import build

    df, t = e.archived_rows()
    pred = e.predictions(df, t)
    table = build.synthetic_examples()
    assert list(table["family"]) == list(build.EXAMPLE_FAMILIES)
    for _, row in table.iterrows():
        eligible = df[(df["family_name"] == row["family"]) & df["resolvable"]]
        i = eligible.sample(1, random_state=config.load()["seed"]).index[0]   # seeded uniform draw among eligible clouds
        assert bool(df.at[i, "resolvable"]) and row["sample"] == df.at[i, "sample_id"]
        assert row["catalog target"] == build.betti(df.loc[i, ["b0", "b1", "b2"]])
        for name, label in build.EXAMPLE_ESTIMATORS.items():
            ok = bool(e.correct(df.loc[[i]], pred[name][[df.index.get_loc(i)]])[0])
            assert row[label] == build.betti(pred[name][df.index.get_loc(i)]) + (" ✓" if ok else " ✗")


def test_role_table_formats_the_shared_counts():
    from neurotopo.report import build, verdicts

    counts = verdicts.role_counts()
    lines = {line.split(" | ")[0].lstrip("| "): line for line in build.role_table().splitlines()}
    for _, row in counts.iterrows():
        cells = lines[row["role"]].strip("| ").split(" | ")[2:]     # after the role and set names
        assert cells == [f"{row[stage][0]}/{row[stage][1]}" for stage in verdicts.STAGES]


def _drawn(monkeypatch, draw, name: str):
    """Run a figure function with figures.save replaced, and return the figure it would have written."""
    from neurotopo.report import figures

    drawn = {}
    monkeypatch.setattr(figures, "save", lambda fig, name, **kw: drawn.update({name: fig}))
    draw()
    return drawn[name]


def _texts(fig) -> str:
    return " ".join(t.get_text() for t in fig.findobj(matplotlib.text.Text)).replace("\n", " ")


def _states_the_registered_results(fig) -> None:
    """The verdict words of the example clouds, the registered H1 counts, and the role-grid cells equal to the
    README role table (verdicts.role_counts)."""
    from neurotopo.report import examples, figures, numbers, verdicts

    texts = _texts(fig)
    for d in figures.OVERVIEW_CLOUDS:
        assert examples.headline(d)["verdict"].replace("\n", " ") in texts
    nums = numbers.collect()
    assert f"{nums['exp3.H1A']}/3" in texts and f"{nums['exp3.H1B']}/3" in texts
    grid = next(ax for ax in fig.axes if ax.images)              # the role grid, the only image panel
    counts = verdicts.role_counts()
    assert [t.get_text() for t in grid.texts] == [f"{row[s][0]}/{row[s][1]}" for _, row in counts.iterrows()
                                                  for s in verdicts.STAGES]


def test_overview_figure_states_the_registered_verdicts(monkeypatch):
    from neurotopo.report import figures

    fig = _drawn(monkeypatch, figures.fig_overview, "fig_overview")
    _states_the_registered_results(fig)
    width, height = fig.get_size_inches()
    assert width / height == pytest.approx(16 / 9, rel=0.01)    # the aspect ratio X shows uncropped
    matplotlib.pyplot.close(fig)


def test_poster_has_the_neurips_shape_and_states_the_registered_verdicts(monkeypatch):
    from neurotopo.report import poster

    fig = _drawn(monkeypatch, poster.fig_poster, "fig_poster")
    _states_the_registered_results(fig)
    texts = _texts(fig)
    assert "??" not in texts and "{{" not in texts              # every {{key}} was filled from results/
    assert "Libor “Burny” Burian" in texts and "Hypercurious Lab" in texts
    width, height = fig.get_size_inches()
    assert width / height == pytest.approx(140 / 90)            # NeurIPS 2026 main-conference poster, landscape
    renderer = fig.canvas.get_renderer()
    for t in fig.texts:                                          # no text block runs off the canvas
        box = t.get_window_extent(renderer)
        assert box.x0 >= 0 and box.y0 >= 0 and box.x1 <= fig.bbox.width and box.y1 <= fig.bbox.height
    matplotlib.pyplot.close(fig)


def test_real_examples_table_uses_source_metadata_and_verdicts():
    from neurotopo.data import source
    from neurotopo.report import build, examples

    table = build.io_examples()
    for _, row in table.iterrows():
        meta = source.real_results()[row["id"]]["meta"]
        assert meta.get("template", meta["source"]) in row["one input (one point)"]
        assert row["3D summary (figure verdict)"] == examples.headline(row["id"])["verdict"].replace("\n", " ")
    assert isinstance(table, pd.DataFrame)
