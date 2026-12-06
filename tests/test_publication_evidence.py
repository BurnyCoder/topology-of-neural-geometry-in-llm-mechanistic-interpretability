"""Release-level regressions against a fixed, independently checked study corpus."""
import json
import re

import pandas as pd
import pytest

from neurotopo import config


def test_published_vector_and_outlier_denominators():
    root = config.path("results")
    if not (root/"science/false_positives.csv").exists():
        pytest.skip("audit tables have not been generated")
    h4 = pd.read_csv(root/"science/h4_datasets.csv")
    fp = pd.read_csv(root/"science/false_positives.csv").set_index(["cohort","comparison"])
    assert (len(h4), int(h4.H4_full_vector.sum()), int(h4.b1_b2_only.sum())) == (44,27,31)
    assert tuple(fp.loc[("catalog","flagged"),["hits","n"]]) == (350,4144)
    assert tuple(fp.loc[("six families","flagged"),["hits","n"]]) == (230,3547)


def test_paired_angular_rank_reversals_and_known_gap_controls():
    root = config.path("results")/"science"
    if not (root/"benchmark.csv").exists():
        pytest.skip("audit tables have not been generated")
    rows = pd.read_csv(root/"benchmark.csv").set_index(["target","group","method"])
    for family in ("arc","sphere"):
        assert rows.at[("catalog",family,"Bb_family_implied"),"P_minus_method"] > 0
        assert rows.at[("angular",family,"Bb_family_implied"),"P_minus_method"] < 0
    controls = pd.read_csv(root/"analytic_controls.csv")
    assert len(controls)==4 and controls.agrees.all()
    assert set(controls.Bc_majority) == {"(1, 0, 0)"}
    for estimator in ("P_alpha_universal", "S_rips_universal", "Ba_fixed_pi"):
        assert controls[estimator].str.fullmatch(r"\(\d+, \d+, \d+\)").all()
    assert controls.Bb_family_implied.isna().all()
    assert (controls.Ba_fixed_pi == controls.expected).all()
    assert (controls.P_alpha_universal == controls.expected).tolist() == [False, True, False, True]

def test_steering_matrix_includes_both_model_checkpoints():
    p = config.path("results")/"science/h6_datasets.csv"
    if not p.exists():
        pytest.skip("audit tables have not been generated")
    h6 = pd.read_csv(p).set_index("id")
    assert len(h6)==44
    for name in ("C3_grokking_WE_init","C3_grokking_WE_memorised"):
        assert h6.at[name,"model_role"]=="checkpoint control"
        assert h6.at[name,"model"]=="untested"
    assert h6["random_loop_p"].isna().all()

def test_blob_calibration_covers_every_degree_size_and_noise_cell():
    p = config.path("results")/"science/blob_score_strata.csv"
    if not (p.parent/"false_positives.csv").exists():
        pytest.skip("audit tables have not been generated")
    d = pd.read_csv(p).set_index(["dimension","n_bin","noise_bin"])
    expected = {(h,n,k) for h in (1,2) for n in range(4) for k in range(3)}
    assert set(d.index)==expected and (d.n_clouds==250).all()
    assert d.hits.sum()==round((d.rate*d.n_clouds).sum())
    assert d.loc[d.valid_bars>0,"pooled_bar_KS_D"].between(0,1).all()

def test_matched_gaussian_comparison_uses_registered_subset():
    p = config.path("results")/"science"
    if not (p/"benchmark.csv").exists():
        pytest.skip("audit tables have not been generated")
    selection = pd.read_csv(p/"mc_selection.csv")
    assert selection.measured_chunks.eq(1).all() and selection.total_chunks.eq(10).all()
    assert selection.measured_clouds.sum()==3120 and selection.eligible_measured_clouds.sum()==2427
    subset = pd.read_csv(p/"mc_subset.csv").query("target=='catalog' and group=='macro'").set_index("method")
    delta = subset.loc["P_alpha_universal","accuracy"] - subset.loc["MC_gaussian3d","accuracy"]
    assert subset.loc["MC_gaussian3d","P_minus_method"] == pytest.approx(delta)

def test_publication_detects_spaced_missing_citations_and_orders_estimators():
    from neurotopo.report.check_publication import check_pdf_references
    from neurotopo.report.science import ordered_estimators

    for excerpt in ("as shown [? ]", "two sources [10, ? ]", "see Figure ??"):
        with pytest.raises(ValueError):
            check_pdf_references(excerpt)
    check_pdf_references("two sources [10, 26]")
    methods = ["P_alpha_universal", "Bb_family_implied", "Bc_majority", "MC_gaussian3d (subset)"]
    assert ordered_estimators(dict.fromkeys(reversed(methods))) == methods

def test_claim_index_covers_the_adjudicated_ledger():
    from neurotopo.report.occurrences import TERMS

    ledger = pd.read_csv(config.ROOT/"reports/reviews/2026-11-26-claims.tsv", sep="\t")
    assert set(TERMS) == set(ledger.claim)

def test_rendered_benchmark_is_independent_of_json_key_order(monkeypatch):
    from neurotopo.report import build

    expected = build.exp1_table()
    scores = build.read_json(build.res("exp1", "summary.json"))
    for name in ("table", "fpr_contractible"):
        scores[name] = dict(reversed(scores[name].items()))
    monkeypatch.setattr(build, "read_json", lambda _: scores)
    assert build.exp1_table() == expected

def test_worked_example_links_back_to_the_readme_walkthrough():
    readme = (config.ROOT / "README.md").read_text(encoding="utf-8")
    example = (config.ROOT / "docs/worked_example.md").read_text(encoding="utf-8")
    anchors = re.findall(r"\]\(\.\./README\.md#([a-z0-9-]+)\)", example)
    headings = re.findall(r"^#{1,6} (.+)$", readme, re.MULTILINE)
    readme_anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
    assert anchors and set(anchors) <= readme_anchors


def test_readme_renders_each_blob_calibration_stratum_as_a_table_row():
    from neurotopo.report import build

    rendered = build.exp1_table()
    strata = build.read_json(build.res("exp1", "summary.json"))["calibration_blobs"]
    for size, summary in strata.items():
        for noise, cell in summary["by_noise_bin"].items():
            low, high = cell["cluster_ci"]
            row = (f"| {size} | {noise} | {cell['hits']} | {cell['n']} | "
                   f"{cell['rate']:.3f} | [{low:.3f}, {high:.3f}] |")
            assert row in rendered


def test_mirror_preserves_historical_git_bytes_and_normalizes_new_text():
    import hashlib
    from neurotopo.report.publish import mirrored_text

    legacy = b"first\r\nsecond\r\n"
    canonical = b"first\nsecond\n"
    git_id = lambda data: hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert mirrored_text(legacy, git_id(legacy)) == legacy
    assert mirrored_text(legacy, git_id(canonical)) == canonical
    assert mirrored_text(legacy, None) == canonical
    assert mirrored_text(b"a\0\r\nb", None) == b"a\0\r\nb"

def test_every_figure_and_animation_is_visible_in_both_readmes():
    from runpy import run_path

    check = run_path(str(config.ROOT / "scripts/check_content_preservation.py"))
    check["check_readme_visuals"](config.ROOT)


def test_readme_visibility_distinguishes_embeds_from_hidden_content():
    from runpy import run_path

    read = run_path(str(config.ROOT / "scripts/check_content_preservation.py"))["readme_visuals"]
    document = """![Shown][figure]

[figure]: ./shown.gif
[Link only](link.gif)
`![Example](literal.gif)`

<details open><details><summary>Hidden</summary>

![Collapsed](hidden.gif)

</details><img src="open.png"></details>

<!-- ![Comment](comment.gif) -->

```mermaid
flowchart LR
  A --> B
```
"""
    view = read(document)
    assert view.images == {"shown.gif", "open.png"}
    assert view.mermaid == 1


def test_paper_keeps_worked_example_controls_and_projection_figures():
    paper = (config.ROOT / "paper/main.tex").read_text(encoding="utf-8")
    figures = set(re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", paper))
    for stem in ("toy", "traversal", "power", "detected_voids", "top10", "exp1_outliers", "scientific_audit"):
        assert f"fig_{stem}.png" in figures


def test_dataset_guide_identifies_every_observation_and_its_reference_test():
    assessment = pd.read_csv(config.path("results") / "science/dataset_assessment.csv")
    guide = (config.ROOT / "reports/findings_per_dataset.md").read_text(encoding="utf-8")
    for row in assessment.itertuples():
        assert (f"| {row.id} | {row.N} | {row.D} | {row.family} | {row.design} | "
                f"{row.p_top_loop:.3f} | {row.p_top_void:.3f} | {row.q_top_loop:.3f} | {row.q_top_void:.3f} |") in guide

def test_explorer_glossary_buttons_point_to_published_terms():
    glossary = (config.ROOT / "docs/glossary.md").read_text(encoding="utf-8")
    headings = re.findall(r"^#{1,3} (.+)$", glossary, re.MULTILINE)
    anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
    docs = config.ROOT / "docs"
    for filename in ("index.html", "examples.html", "worked_example.html"):
        content = (docs / filename).read_text(encoding="utf-8")
        terms = set(re.findall(r"""(?:q|term)\(["']([a-z0-9_-]+)["']""", content))
        terms.update(re.findall(r"glossary\.md#([\w-]+)", content))
        assert terms <= anchors, (filename, terms - anchors)
        assert 'onclick="openGloss()"' in content

    # The table attaches help by row label. A label change can silently remove a working button.
    page = (docs / "index.html").read_text(encoding="utf-8")
    row_terms = json.loads(re.search(r"const TERMS = (\{.*?\});", page, re.DOTALL).group(1))
    assert {slug for pairs in row_terms.values() for slug, _ in pairs} <= anchors
    inventory = json.loads((docs / "data/manifest.json").read_bytes())
    for group in inventory.values():
        for item in group:
            data = json.loads((docs / "data" / (item["id"] + ".json")).read_bytes())
            assert {row[0] for row in data["rows"]} == set(row_terms)


def test_high_margin_scores_show_both_weightings_of_the_same_clouds():
    import numpy as np

    root = config.path("results")
    rows = pd.read_csv(root / "exp1/per_cloud.csv.gz")
    rows = rows[rows.rho_A >= 4]
    target = rows[["b0", "b1", "b2"]].to_numpy()
    family_map = json.loads((root / "power/val_tuning.json").read_bytes())["family_map"]
    estimates = {
        "P": rows[["b0_pred", "b1_alpha_univ", "b2_alpha_univ"]].to_numpy(),
        "Bb": np.stack(rows.family_pred.map(family_map)),
    }
    texts = [(config.ROOT / path).read_text(encoding="utf-8")
             for path in ("README.md", "paper/main.tex", "reports/exp1_synthetic.md")]
    for prediction in estimates.values():
        hits = (prediction[:, 0] == target[:, 0]) & ((prediction[:, 1:] == target[:, 1:]).all(axis=1)
                                                     | rows.family_name.eq("polytope").to_numpy())
        by_family = pd.Series(hits, index=rows.index).groupby(rows.family_name)
        for text in texts:
            assert f"{by_family.mean().mean():.3f}" in text and f"{hits.mean():.3f}" in text


def test_preservation_check_catches_a_loss_within_one_record():
    from runpy import run_path

    check_records = run_path(str(config.ROOT / "scripts/check_content_preservation.py"))["check_records"]
    before = [{"id": "a", "values": [1, 2]}, {"id": "b", "values": [3]}]
    check_records(before, list(reversed(before)), "observations")
    repeated = [{"id": "a", "variable": ordering, "score": value} for ordering, value in (("day", 1), ("time", 2))]
    check_records(repeated, list(reversed(repeated)), "alignments")
    with pytest.raises(ValueError):
        check_records(repeated, [repeated[0], repeated[0]], "alignments")
    for damaged in ([before[0]], [before[0], {"id": "b"}],
                    [before[0], {"id": "b", "values": [None]}],
                    [before[0], {"id": "b", "values": []}]):
        with pytest.raises(ValueError):
            check_records(before, damaged, "observations")


def test_reported_proxy_cutoffs_and_adjusted_voids_match_their_evidence():
    from scipy.stats import false_discovery_control

    root = config.path("results")
    outliers = json.loads((root / "exp1/outliers.json").read_bytes())
    report = (config.ROOT / "reports/exp1_synthetic.md").read_text(encoding="utf-8")
    for factor, row in outliers["sensitivity"].items():
        assert (f"| {float(factor):g} | {row['n_outlier_contractible']} | "
                f"{row['P_alpha_universal']:.4f} | {row['S_rips_universal']:.4f} |") in report
    p = outliers["fpr"]["P_alpha_universal"]["outlier"]
    s = outliers["fpr"]["S_rips_universal"]["outlier"]
    assert f"| {outliers['far_factor']:g} | {p['n']} | {p['fp']/p['n']:.4f} | {s['fp']/s['n']:.4f} |" in report

    observed = pd.read_csv(root / "exp2/invariants.csv").set_index("id")
    for degree in ("loop", "void"):
        assert observed[f"q_top_{degree}"].to_numpy() == pytest.approx(false_discovery_control(observed[f"p_top_{degree}"]))
    adjusted_voids = set(observed.index[observed.q_top_void < 0.05])
    assert adjusted_voids == {"R3_tms_n6", "R3_tms_n8", "R3_tms_n20"}


def test_outlier_sensitivity_reconstructs_from_the_pinned_points():
    import numpy as np
    from scipy.spatial import cKDTree
    from neurotopo.data import synthetic

    if not (config.path("inputs") / "synth/test_cells.npz").exists():
        pytest.skip("fetch the pinned synthetic inputs for the raw geometry check")
    root = config.path("results")
    sample = synthetic.load("test")
    data = pd.read_csv(root / "exp1/per_cloud.csv.gz").set_index("sample_id")
    audit = pd.read_csv(root / "science/false_positive_rows.csv.gz").set_index("sample_id")
    ids = pd.Index(sample.meta.sample_id)
    pd.testing.assert_index_equal(ids, data.index)
    audit = audit.loc[ids]

    # Reuse distances for all multipliers. Comparing products also handles a zero median.
    distance_summary = np.empty((len(sample), 2))
    for i in range(len(sample)):
        distances = cKDTree(sample.gt(i)).query(sample.cloud(i))[0]
        distance_summary[i] = (distances.max(), np.median(distances))
    maximum, median = distance_summary.T
    results = json.loads((root / "exp1/outliers.json").read_bytes())
    positive = {
        "P_alpha_universal": (data.b1_alpha_univ > 0) | (data.b2_alpha_univ > 0),
        "S_rips_universal": (data.b1_rips_univ > 0) | (data.b2_alpha_univ > 0),
    }
    eligible = data.resolvable & data.b0.eq(1) & data.b1.eq(0) & data.b2.eq(0)
    np.testing.assert_array_equal(eligible, audit.eligible)
    np.testing.assert_array_equal(positive["P_alpha_universal"], audit.fp)
    for factor, row in results["sensitivity"].items():
        selected = eligible & (maximum > float(factor) * median)
        assert selected.sum() == row["n_outlier_contractible"]
        for method, hits in positive.items():
            assert hits[selected].mean() == pytest.approx(row[method])
    flagged = maximum > results["far_factor"] * median
    np.testing.assert_array_equal(flagged, audit.flag)
    for method, hits in positive.items():
        row = results["fpr"][method]["outlier"]
        selected = eligible & flagged
        assert (hits[selected].sum(), selected.sum()) == (row["fp"], row["n"])


def test_plots_show_their_weighting_and_proxy_groups(monkeypatch):
    import matplotlib.pyplot as plt
    from neurotopo.report import figures

    # A JSON object's insertion order is unrelated to the numeric order of the margins.
    root = config.path("results") / "exp1"
    scores = json.loads((root / "summary.json").read_bytes())
    for method, bins in scores["accuracy_by_rho"].items():
        scores["accuracy_by_rho"][method] = dict(reversed(bins.items()))
    flags = json.loads((root / "outliers.json").read_bytes())
    monkeypatch.setattr(figures, "read_json", lambda path: scores if path.name == "summary.json" else flags)
    rendered = {}
    monkeypatch.setattr(figures, "save", lambda fig, name: rendered.update({name: fig}))
    try:
        figures.fig_exp1_by_rho()
        figures.fig_exp1_outliers()
        margin = rendered["fig_exp1_by_rho"].axes[0]
        bins = [b.get_text() for b in margin.get_xticklabels()]
        assert bins[0] == "[0.0, 0.25)" and bins[-1] == "[4.0, inf)"
        assert "equal weight per cloud" in margin.get_ylabel()
        for line in margin.get_lines():
            method = line.get_label()
            if method in scores["accuracy_by_rho"]:
                assert list(line.get_ydata()) == [scores["accuracy_by_rho"][method][b] for b in bins]
        outlier = rendered["fig_exp1_outliers"].axes[0]
        assert set(outlier.get_legend_handles_labels()[1]) == {"Proxy unflagged", "Proxy flagged"}
        assert any("trigger for P" in note.get_text() for note in outlier.texts)
    finally:
        for fig in rendered.values():
            plt.close(fig)


def test_claim_index_points_to_the_final_rendered_audit_pages():
    from neurotopo.report.occurrences import TERMS
    from neurotopo.report.science import REVIEW

    entries = pd.read_csv(config.path("results") / "science/claim_occurrences.csv", dtype=str)
    for path in ("docs/scientific-audit.html", f"reports/reviews/{REVIEW}.md"):
        lines = (config.ROOT / path).read_text(encoding="utf-8").splitlines()
        expected = {}
        for claim, pattern in TERMS.items():
            matches = [str(i) for i, line in enumerate(lines, 1) if re.search(pattern, line, re.I)]
            if matches:
                expected[claim] = ",".join(matches)
        assert entries[entries.path == path].set_index("claim").line_numbers.to_dict() == expected


def test_latex_macros_are_unique_and_escaped():
    # Regression (D16): toy.n vs toy.N must produce distinct LaTeX macro names with valid LaTeX escaping.
    from neurotopo.report import numbers

    nums = numbers.collect()
    tex = numbers.latex_macros(nums)
    names = re.findall(r"\\newcommand\{\\([A-Za-z]+)\}", tex)
    assert len(names) == len(nums) == len(set(names))
    assert r"$\infty$" in tex


def test_verdicts_handle_all_44_datasets_without_keyerror():
    # Regression (D16): method_b and method_b10 must return booleans for every dataset including NO_CONCEPTS/controls.
    from neurotopo.data import source
    from neurotopo.report import verdicts

    ids = source.dataset_ids()
    assert len(ids) == 44
    for d in ids:
        assert isinstance(verdicts.method_b(d), bool)
        assert isinstance(verdicts.method_b10(d), bool)


def test_explorer_dynamic_rmax_covers_all_bars():
    # Regression (D16): dynamic rMax(d) = max(1.5, maxDeath * 1.15) must exceed every finite bar including C3_llama_counting_init.
    docs = config.ROOT / "docs"
    page = (docs / "index.html").read_text(encoding="utf-8")
    assert "function rMax(" in page
    inventory = json.loads((docs / "data/manifest.json").read_bytes())
    max_seen = 0.0
    for group in inventory.values():
        for item in group:
            data = json.loads((docs / "data" / (item["id"] + ".json")).read_bytes())
            deaths = [b[1] for arr in (data["h1"], data["h2"]) for b in arr if isinstance(b[1], (int, float))]
            rm = max(1.5, (max(deaths) if deaths else 0.0) * 1.15)
            for b in data["h1"] + data["h2"]:
                assert b[1] < rm
            if deaths:
                max_seen = max(max_seen, max(deaths))
    assert max_seen > 4.5  # C3_llama_counting_init has death ~4.542


def test_hf_dataset_card_lists_all_dirs_and_places_audit_before_licences():
    # Regression (D16): hub.dataset_card lists all results dirs and places audit summary above Licences.
    from neurotopo.data import hub

    manifest = {"source_commit": "4c5f3b665381380c81af22827bb3959032dac417",
                "test_params": {"max_abs_diff_vs_cache": 0.0}}
    card = hub.dataset_card(manifest, include_results=True)
    for token in ("exp3_posthoc", "exp9_audit4", "toy", "loops", "voids", "publication", "reports/reviews/"):
        assert token in card
    assert card.index("## Independent audits") < card.index("## Licences")
    card_inputs = hub.dataset_card(manifest, include_results=False)
    assert "## Independent audits" not in card_inputs
