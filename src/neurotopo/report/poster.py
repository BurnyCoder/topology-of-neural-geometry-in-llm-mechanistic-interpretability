"""The whole study as a NeurIPS main-conference poster (README "The study as a NeurIPS poster").

Global context: NeurIPS 2026 prints main-conference posters at 140 cm x 90 cm, landscape
(https://neurips.cc/Conferences/2026/PosterInstructions). The canvas here is 28 x 18 inches, the same 14:9 shape at
about half size, so printing at 140 x 90 cm doubles every font (13 pt body text here prints at about 26 pt).
Every number in the text is a {{key}} placeholder that report/numbers.render fills from results/, as in the README.
The panels are drawn by the overview figure's helpers in report/figures.py, so the poster, the 16:9 overview and the
README role table show the same counts and the same verdict words.
"""

from __future__ import annotations

import re
import textwrap

import matplotlib.pyplot as plt

from neurotopo import config
from neurotopo.report import figures, numbers, verdicts

SIZE = (28, 18)                       # inches; 28:18 = 140:90
BLUE = "#30638e"                      # the overview figure's flow-box and bar colour (report/figures.py)
BODY, HEADING = 13, 19                # font sizes in points
NBSP = " "                       # no-break space
MARGIN, GUTTER = 0.015, 0.015         # figure fractions
WIDTH = (1 - 2 * MARGIN - 3 * GUTTER) / 4                     # four equal columns
X = [MARGIN + i * (WIDTH + GUTTER) for i in range(4)]
TOP = 0.835                           # first row of column content, under the title band and the flow row
REPO = "github.com/BurnyCoder/topology-of-neural-geometry-in-llm-mechanistic-interpretability"
SITE = "burnycoder.github.io/topology-of-neural-geometry-in-llm-mechanistic-interpretability"

# Poster text by section. Strings starting with "• " are bullets; {{key}} and {{key:digits}} are filled from
# results/ by numbers.render (poster.* keys are added in fig_poster). The wording follows the README summary and
# the paper's discussion; cloud verdicts appear only in the panel titles, which use report/examples.headline.
MOTIVATION = [
    "Interpretability studies report shapes in neural representations: circles for weekdays and months [1], "
    "sine and cosine components in grokked modular addition [2], a helix in GPT-2's positional embeddings [3], and "
    "approximate loops for colours and dates in text embeddings [4].",
    "Moving activations along a fitted manifold can shift a model's output through adjacent days in order [5]. A "
    "loop that the semantic cycle travels around once is therefore a candidate steering path."]
QUESTION = [
    "Is there a hole you can travel around in the measured point cloud, and does following the semantic cycle "
    "(Monday → Tuesday → … → Sunday) go around it exactly once?",
    "We compare the source's fitted shape with a direct measurement on the same points, under preregistered "
    "decision rules."]
DATA = [
    "{{sci.n_real}} labelled point clouds from the shape-fitting project, each projected onto its top three "
    "principal components (PCs). A point is a hidden state from one prompt (or a class mean), or one row or "
    "column of a weight matrix.",
    "• Language models: Llama-3.1-8B hidden states (weekdays, months, days with times, colours, years, counting, "
    "temperature, age, true/false city statements), Pythia-410M counting, GPT-2 positional weight rows.",
    "• Toy networks: grokked modular addition (one embedding per residue mod 113), toy models of superposition "
    "(feature weight directions).",
    "• Controls: random-initialization and memorization checkpoints, a dense toy model, and {{poster.n_c1}} random "
    "walks and Gaussian processes."]
METHOD_A = [
    "The source fitter chooses among 13 shape families. The chosen family and its parameters give exact Betti "
    "numbers (β₀, β₁, β₂): components, independent loops and enclosed voids. A hole counts only if it is resolvable "
    "at the noise level (margin ratio ρ_A ≥ 1)."]
METHOD_B = [
    "Alpha-complex persistent homology over 𝔽₂ (GUDHI) scores the most persistent loop by its death/birth ratio. It "
    "is ranked against design-matched Monte Carlo clouds (registered gate: nominal p < 0.05; Benjamini–Hochberg "
    "q < 0.05 is reported post hoc across all 44 clouds)."]
TRAVERSAL = [
    "A circular coordinate θ (DREiMac, cohomology over 𝔽₄₇) is averaged per concept. The concepts must align with "
    "the semantic order (alignment R, label-permutation p, Holm over the six registered alignments) and wind once "
    "(winding ±1). Method B repeats the test in the top ten PCs."]
HYPOTHESES = [
    "H1: weekdays, months and residues meet every condition, per method.  H2: ordinal concepts and controls do not.  "
    "H3: days with times meet them.  H4 (descriptive): how well the rules separate cyclic from ordinal sets.  "
    "H5: persistence recovers known topology on synthetic clouds, against baselines.  H6: steering around a passing "
    "loop moves the concept once around its cycle (untested)."]
ROBUSTNESS = [
    "• Rips instead of alpha in 3D: leading loop ratio of hues {{exp5.colors.alpha3_pi1:2}} → "
    "{{exp5.colors.rips3_pi1:2}}, months {{exp5.months.alpha3_pi1:2}} → {{exp5.months.rips3_pi1:2}}, weekdays "
    "{{exp5.weekdays.alpha3_pi1:2}} → {{exp5.weekdays.rips3_pi1:2}}.",
    "• Subsampling with a size-matched reference keeps a 3D loop in a fraction {{audit.stab.colors.matched:2}} of "
    "draws for hues, {{audit.stab.months.matched:2}} for months, {{audit.stab.grok.matched:2}} for residues and "
    "{{audit.stab.daystime.matched:2}} for days with times.",
    "• The ten-PC loop test flags {{audit4.n_sig}} of {{audit4.n}} smooth random curves."]
RESULTS = [
    "• Residues mod 113 align with the registered 3D coordinate (R = {{exp3.grok.thetaB.R:3}}) and wind once, then "
    "lack the required ten-PC coordinate.",
    "• Hues align and wind once in 3D (R = {{exp3.colors.thetaB.R:3}}), but the prompt colours' own RGB triples give "
    "a hue-aligned loop too (p = {{audit.rgb.p}}).",
    "• Weekdays: loop test p = {{exp2.weekdays.p_top_loop}}. Months align and wind once only after a post hoc "
    "coordinate setting. Days with times: the passing loop fills one day's prompts.",
    "• No ordinal concept, random-initialization network or random process passes a traversal stage; one "
    "random-initialization network has a 3D loop.",
    "• The registered H1-B criteria tell cyclic from ordinal sets with balanced accuracy {{exp3.H4.conj_B:2}}, the "
    "chance level. Methods A and B agree on the full Betti vector for {{sci.h4_full}}/{{sci.n_real}} clouds."]
BENCHMARK = [
    "{{poster.test_clouds_comma}} test clouds from {{exp0.test_families}} shape families with known Betti numbers, "
    "scored on the {{poster.n_eligible_comma}} resolvable ones: exact Betti-vector accuracy averaged over families, "
    "with 95% generator-chunk bootstrap intervals."]
BENCHMARK_FINDINGS = [
    "• P beats the majority control Bc (P − Bc = {{exp1.diff.Bc:3}}) but trails the tuned threshold Ba "
    "({{exp1.diff.Ba:3}}) and the fitted-family baseline Bb ({{exp1.diff.Bb:3}}).",
    "• Ablation: Rips instead of alpha for loops raises accuracy (P − S = {{exp1.diff.S:3}}).",
    "• P leads Bb on arcs ({{exp1.P.arc:3}} vs {{exp1.Bb.arc:3}}) and on spheres or caps ({{exp1.P.sphere:3}} vs "
    "{{exp1.Bb.sphere:3}}) under the catalog convention; both leads reverse when the target uses the actual angular "
    "domains.",
    "• Among eligible contractible clouds flagged by distance to the sampled shape, P reports a loop or void in "
    "{{sci.fpr.all.flag.hits}}/{{sci.fpr.all.flag.n}}."]
CONCLUSIONS = [
    "• A round-looking projection does not establish a traversable hole: the fitted shape, a significant loop and a "
    "once-around traversal answer different questions on the same clouds.",
    "• Strongest positive result, in 3D only: residues and hues align and wind once. The full registered test passes "
    "{{exp3.H1A}}/3 primary datasets by A and {{exp3.H1B}}/3 by B.",
    "• All real-data evidence is observational geometry. Steering (H6) is untested; other layers, prompts, "
    "projections and training seeds remain open."]
REFERENCES = [
    "[1] Engels et al., ICLR 2025, arXiv:2405.14860.  [2] Nanda et al., ICLR 2023, arXiv:2301.05217.  [3] Yedidia, "
    "LessWrong, 2023.  [4] Modell et al., 2025, arXiv:2505.18235.  [5] Wurgaft et al., 2026, arXiv:2605.05115.  "
    "Tools: GUDHI, DREiMac, ripser.py."]


def _height(fig, artist) -> float:
    """Height of a drawn text in figure fractions."""
    return artist.get_window_extent(fig.canvas.get_renderer()).height / fig.bbox.height


def _block(fig, x: float, y: float, title: str | None, paragraphs: list[str], nums: dict, width: float = WIDTH,
           **text) -> float:
    """Draw an optional heading and wrapped paragraphs with their top at (x, y) in figure fractions; return the y
    under the block. Bullets wrap with a hanging indent. A paragraph wider than `width` raises, so text never runs
    into the next column."""
    if title:
        y -= _height(fig, fig.text(x, y, title, fontsize=HEADING, weight="bold", color=BLUE, va="top")) + 0.006
    em = 0.62 if text.get("weight") == "bold" else 0.55          # average character width in DejaVu Sans, in em
    chars = int(width * SIZE[0] * 72 / (em * BODY))
    for p in paragraphs:
        # A no-break space (U+00A0) keeps a relation with its value on one line; textwrap breaks only at ASCII
        # whitespace (https://docs.python.org/3/library/textwrap.html).
        p = re.sub(r" ([=≥−]) ", NBSP + r"\1" + NBSP, numbers.render(p, nums))
        lines = textwrap.fill(p, chars, subsequent_indent="   " if p.startswith("• ") else "")
        t = fig.text(x, y, lines, fontsize=BODY, va="top", linespacing=1.35, **text)
        if t.get_window_extent(fig.canvas.get_renderer()).width > width * fig.bbox.width:
            raise ValueError(f"poster paragraph wider than its column: {p[:60]}")
        y -= _height(fig, t) + 0.007
    return y - 0.012


def fig_poster() -> None:
    """The poster: title band, analysis flow, then four columns (motivation, question, data and example clouds;
    method diagram and definitions; results on the observed clouds; synthetic benchmark, conclusions, references)."""
    tex = (config.ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    nums = numbers.collect() | {"poster.n_c1": len(verdicts.role_groups()[-1][1]),     # random walks and GPs
                                "poster.date": re.search(r"\\date\{(.+?)\}", tex).group(1)}
    fig = plt.figure(figsize=SIZE)
    # Title band.
    # A figure-level patch needs the figure transform (https://matplotlib.org/stable/api/figure_api.html).
    fig.add_artist(plt.Rectangle((0, 0.905), 1, 0.095, transform=fig.transFigure, color=BLUE, zorder=0))
    fig.text(0.5, 0.968, "Do cyclic concepts in neural networks go around a hole?", ha="center", va="center",
             fontsize=40, weight="bold", color="white")
    fig.text(0.5, 0.925, numbers.render("Libor “Burny” Burian  ·  Hypercurious Lab  ·  {{poster.date}}  ·  Topology "
                                        "of neural geometry: fitted shapes, persistent homology and once-around "
                                        "traversal on {{sci.n_real}} point clouds", nums),
             ha="center", va="center", fontsize=17, color="white")
    figures.flow_row(fig, 0.872, k=2)
    # Column 1: motivation, question, data, two example clouds.
    y = _block(fig, X[0], TOP, "1  Motivation", MOTIVATION, nums)
    y = _block(fig, X[0], y, "2  Question", QUESTION, nums)
    y = _block(fig, X[0], y, "3  Data", DATA, nums)
    for j, d in enumerate(figures.OVERVIEW_CLOUDS):
        ax = fig.add_axes([X[0] + j * WIDTH / 2, y - 0.205, WIDTH / 2, 0.16], projection="3d")
        figures.cloud_panel(ax, d, figures.OVERVIEW_TITLES[d], k=1.35)
    _block(fig, X[0], y - 0.215, None, ["Colour: position in the semantic cycle. Titles: figure verdicts in 3D."],
           nums, color="#555555")
    # Columns 2 and 3, top: the pipeline diagram across both.
    y = _block(fig, X[1], TOP, "4  Method: two instruments and one traversal test", [], nums)
    span = 2 * WIDTH + GUTTER
    figures.pipeline(fig.add_axes([X[1], y - 0.175, span, 0.175]), k=1.25)
    below = y - 0.19
    # Column 2: definitions and hypotheses.
    y = _block(fig, X[1], below, "Method A: topology of the fitted shape", METHOD_A, nums)
    y = _block(fig, X[1], y, "Method B: persistent homology of the points", METHOD_B, nums)
    y = _block(fig, X[1], y, "Traversal test", TRAVERSAL, nums)
    y = _block(fig, X[1], y, "Registered hypotheses", HYPOTHESES, nums)
    _block(fig, X[1], y, "Robustness", ROBUSTNESS, nums)
    # Column 3: results on the observed clouds.
    y = _block(fig, X[2], below, "5  Results on the observed clouds", [
        "Registered H1: {{exp3.H1A}}/3 primary datasets pass by fitted shape (A) and {{exp3.H1B}}/3 by persistent "
        "homology (B)."], nums, weight="bold")
    ax = fig.add_axes([X[2] + 0.07, y - 0.205, WIDTH - 0.07, 0.17])
    figures.role_grid(ax, k=1.45)
    ax.set_xlabel("34 registered & exploratory-cyclic sets meeting each stage\n(tests: higher is support; controls: lower is better)", fontsize=10.5)
    _block(fig, X[2], y - 0.245, None, RESULTS, nums)
    # Column 4: synthetic benchmark, conclusions, references.
    y = _block(fig, X[3], TOP, "6  Synthetic benchmark", BENCHMARK, nums)
    figures.benchmark_bars(fig.add_axes([X[3] + 0.065, y - 0.17, WIDTH - 0.07, 0.165]), k=1.45)
    y = _block(fig, X[3], y - 0.205, None, BENCHMARK_FINDINGS, nums)
    y = _block(fig, X[3], y, "7  Conclusions", CONCLUSIONS, nums)
    y = _block(fig, X[3], y, "References", REFERENCES, nums, color="#555555")
    fig.text(0.5, 0.015, f"Code, data, paper and preregistration: {REPO}   ·   Interactive explorer: {SITE}",
             ha="center", va="bottom", fontsize=BODY, color=BLUE)
    figures.save(fig, "fig_poster", tight=False)
