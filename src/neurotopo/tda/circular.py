"""Method B hole coordinate theta_B: circular coordinates from persistent cohomology (DREiMac).

Global context: de Silva, Morozov & Vejdemo-Johansson (2011, doi:10.1007/s00454-011-9344-x) turn a persistent
cohomology class into a circle-valued map theta: X -> S^1 that goes once around the corresponding hole.
DREiMac (Perea, Scoccola & Tralie, JOSS 2023, doi:10.21105/joss.05791; github.com/scikit-tda/DREiMac) implements
sparse circular coordinates on landmarks. The traversal test (stats/circular.py) then asks whether concepts
sit around theta_B in their semantic order. Parameters are fixed by the preregistration (section 4.6):
prime 47, n_landmarks = min(N, 200), perc = 0.5, cocycle_idx = 0 (most persistent class).
"""

from __future__ import annotations

import numpy as np
from dreimac import CircularCoords


def circular_coordinates(points: np.ndarray, prime: int = 47, max_landmarks: int = 200, perc: float = 0.5,
                         cocycle_idx: int = 0, standard_range: bool = True) -> dict:
    """theta_B (N,) for a persistent Rips cohomology class, plus that class's (birth, death) in radius
    units for comparison with the alpha H1 bar. DREiMac's diagrams are Rips diameters, hence the / 2.

    Caveat (DREiMac 0.3.2, get_covering_partition / _sparse_integrate): any point whose distance to the
    nearest landmark is >= cover_radius is counted in `uncovered` and assigned landmark 0's angle by DREiMac
    rather than NaN; callers should inspect `uncovered` before interpreting `theta`.
    """
    pts = np.asarray(points, dtype=np.float64)
    n_land = int(min(len(pts), max_landmarks))
    cc = CircularCoords(pts, n_landmarks=n_land, prime=prime, maxdim=1)
    dgm1 = np.asarray(cc.dgms_[1]) if hasattr(cc, "dgms_") else np.zeros((0, 2))
    if dgm1.size == 0 or cocycle_idx < 0 or cocycle_idx >= len(dgm1):
        return {"theta": None, "bar": None, "n_landmarks": n_land, "error": "no H1 class",
                "candidate_bar": None, "uncovered": None, "cover_radius": None}
    # DREiMac EMCoords.__init__ already sorts cc.dgms_[1] by descending additive persistence (death - birth),
    # so indexing cocycle_idx directly matches DREiMac's own class selection even under exact lifetime ties.
    bar = (dgm1[cocycle_idx] / 2.0).tolist()
    try:
        # standard_range=True (preregistered) requires Rips death >= 2 x birth (DREiMac 0.3.2 EMCoords.get_cover_radius),
        # which DREiMac documents as guaranteeing the class is non-trivial in the Cech complex (provided cover_radius
        # covers the cloud; https://dreimac.scikit-tda.org/en/latest/theory.html); False only guarantees it in Rips.
        # (DREiMac's default prime is 41; the preregistered 47 is passed explicitly.)
        theta = cc.get_coordinates(perc=perc, cocycle_idx=cocycle_idx, standard_range=standard_range)
    except Exception as exc:
        # Expected DREiMac refusals mean "no usable loop" (deviations D3); any other exception is a bug.
        msg = str(exc).lower()
        if not any(tok in msg for tok in ("too short", "do not intersect", "integral lift")):
            raise
        return {"theta": None, "bar": None, "n_landmarks": n_land, "error": str(exc)[:120],
                "candidate_bar": bar, "uncovered": None, "cover_radius": None}
    uncovered = int(np.sum(cc._dist_land_data.min(axis=0) >= cc._r_cover))
    return {"theta": np.asarray(theta, dtype=np.float64), "bar": bar, "n_landmarks": n_land, "error": None,
            "candidate_bar": bar, "uncovered": uncovered, "cover_radius": float(cc._r_cover)}
