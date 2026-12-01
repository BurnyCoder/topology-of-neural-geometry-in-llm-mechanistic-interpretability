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

def test_paper_keeps_worked_example_controls_and_projection_figures():
    paper = (config.ROOT / "paper/main.tex").read_text(encoding="utf-8")
    figures = set(re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", paper))
    for stem in ("toy", "traversal", "power", "detected_voids", "top10", "exp1_outliers", "scientific_audit"):
        assert f"fig_{stem}.png" in figures


def test_dataset_guide_identifies_every_observation_and_its_reference_test():
    assessment = pd.read_csv(config.path("results") / "science/dataset_assessment.csv")
    guide = (config.ROOT / "reports/findings_per_dataset.md").read_text(encoding="utf-8")
    for row in assessment.itertuples():
        assert f"| {row.id} | {row.N} | {row.D} | {row.family} | {row.design} | {row.p_top_loop:.3f} | {row.p_top_void:.3f} |" in guide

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
