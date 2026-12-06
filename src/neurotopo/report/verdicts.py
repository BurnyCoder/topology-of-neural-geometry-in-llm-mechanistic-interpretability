"""Per-dataset verdicts read from results/, shared by the README role table and the plain-language example figure.

Global context: "goes around" means the alignment of a hole coordinate with the concept's semantic cycle has
p < 0.05 (unadjusted) and winding number +-1 (experiments.alignment.passes), for the concept variable only
(ordinal sets: 7 or 12 value bins; days_time: day; the exploratory mod-10/100 variables are excluded).
"""

from __future__ import annotations

from functools import lru_cache

import pandas as pd

from neurotopo import config
from neurotopo.experiments.alignment import passes
from neurotopo.experiments.common import read_json


@lru_cache(maxsize=1)
def _data() -> dict:
    r = config.path("results")
    return {"inv": pd.read_csv(r / "exp2" / "invariants.csv").set_index("id"),
            "topo": pd.read_csv(r / "exp0" / "real_topology.csv").set_index("id"),
            "a0": read_json(r / "exp0" / "real_alignment.json"),
            "mb": read_json(r / "exp3" / "method_b.json"),
            "ph": read_json(r / "exp3" / "posthoc_relaxed_range.json")}


def concept_record(d: str, r: dict) -> bool:
    """True for an alignment record of the dataset's concept variable: no mod-10/100 variable, and for days + times
    of day the day ("day of week", the label source.concepts gives it), not the time of day."""
    return "mod" not in r["variable"] and (d != "R5c_llama_days_time" or r["variable"] == "day of week")


def _around(d: str, recs: list) -> bool:
    return any(passes(r) for r in recs if concept_record(d, r))


def loop(d: str) -> bool:
    """Significant top-3 loop under the design-matched Monte Carlo null (Exp2)."""
    return bool(_data()["inv"].loc[d, "p_top_loop"] < 0.05)


def method_a(d: str) -> bool:
    """Resolvable hole of the fitted shape (rho_A >= 1) that the concept goes around in theta_A (Exp0)."""
    t, a0 = _data()["topo"], _data()["a0"]
    return bool(t.loc[d, "hole"] and t.loc[d, "resolvable"]
                and _around(d, [r for r in a0 if r["id"] == d and r["kind"] == "hole"]))


def method_b(d: str) -> bool:
    """Significant loop that the concept goes around in the preregistered theta_B, 3D (Exp3)."""
    m = _data()["mb"].get(d)
    return bool(m and m["loop"] and _around(d, m["records3"]))


def method_b10(d: str) -> bool:
    """method_b plus the preregistered top-10-PC check (d): the full H1-B rule."""
    if d in config.load()["groups"]["cyclic_primary"]:
        return bool(read_json(config.path("results") / "exp3/summary.json")["H1"][d]["B"]["pass"])
    m = _data()["mb"].get(d)
    if not m:
        return False
    good = {r["variable"] for r in m["records3"] if concept_record(d, r) and passes(r)}
    return bool(m["loop"] and any(r["variable"] in good and passes(r) for r in m.get("records10", [])))


def posthoc(d: str) -> bool:
    """Goes around once in 3D with DREiMac standard_range=False (post hoc, deviation D5)."""
    return _around(d, _data()["ph"].get(d, {}).get("3d", {}).get("records", []))


# The README role table's columns, in order: each stage's name and the per-dataset verdict that counts for it.
STAGES = {"loop in top-3 PCs (MC null, p < 0.05)": loop,
          "A: resolvable fitted hole, goes around": method_a,
          "B: loop, goes around (θ_B, 3D)": method_b,
          "B + top-10 check (full H1-B rule)": method_b10,
          "goes around once, post hoc (3D)": posthoc}


def role_groups() -> list[tuple[str, list[str]]]:
    """Real data by role: test sets (cyclic concepts) vs negative controls (ordinal concepts, random-init networks,
    random processes), with the registered group memberships from configs/base.yaml."""
    groups = config.load()["groups"]
    c1 = sorted(d for d in _data()["inv"].index if d.startswith("C1_"))
    return [("test: cyclic, primary (H1)", groups["cyclic_primary"]),
            ("test: cyclic, secondary (H3)", groups["cyclic_secondary"]),
            ("test: cyclic, exploratory", ["R7_llama_colors"]),
            ("negative control: ordinal concepts (H2)", groups["ordinal"]),
            ("control: random-init networks (H2)", groups["init_controls"]),
            ("control: random walks / Gaussian processes (H2)", c1)]


def role_counts() -> pd.DataFrame:
    """Per role group: its datasets and, per stage, (datasets meeting it, datasets in the group). Shared by the
    README role table (report/build.py) and the overview figure (report/figures.py), so both show the same counts."""
    return pd.DataFrame([{"role": role, "ids": ids, **{s: (sum(bool(f(d)) for d in ids), len(ids))
                                                        for s, f in STAGES.items()}}
                         for role, ids in role_groups()])
