"""Assign topology and feature-size proxies to the registered fitted-shape catalog.

Hatcher, Algebraic Topology, ch. 2, gives the homology of the ideal objects
(https://pi.math.cornell.edu/~hatcher/AT/ATpage.html). The source describes
near-complete arcs and caps as closed and assigns component counts to centres.
Those conventions and the heuristic margins are documented in docs/analytic_topology.md.
"""

from __future__ import annotations

import math

import numpy as np

ARC_FULL = 0.98          # reference constant for source Arc.FULL (curves.py:62); describe() emits bool `closed`
SPHERE_FULL = 0.98       # reference constant for source Sphere.FULL (surfaces.py); describe() emits bool `closed`
INF = float("inf")


def _result(b0, b1, b2, dim, homotopy, margin, n_boundary=0, genus=None, manifold=True, orientable=True, note=""):
    """Assemble the invariants; chi = b0 - b1 + b2 always (Euler-Poincare formula)."""
    return {"b0": int(b0), "b1": int(b1), "b2": int(b2), "chi": int(b0 - b1 + b2), "genus": genus,
            "n_boundary": n_boundary, "orientable": orientable, "dim": dim, "manifold": manifold,
            "homotopy": homotopy, "margin": float(margin), "note": note}


def _min_pairwise(points) -> float:
    """Smallest distance between two distinct points (inf for fewer than 2 points)."""
    p = np.asarray(points, dtype=np.float64).reshape(-1, 3)
    if len(p) < 2:
        return INF
    d = np.linalg.norm(p[:, None] - p[None], axis=-1)
    return float(d[np.triu_indices(len(p), 1)].min())


def helix_end_gap(params: dict) -> float:
    """Distance between the two ends of a helix c + r cos t e1 + r sin t e2 + h t / (2 pi) e3, t in [-pi turns,
    pi turns] (source curves.py:154). Its margin is this gap, or the pitch |h| if turns > 1 and |h| is smaller:
    then pitch sets this heuristic feature size. Offset homology is a separate calculation."""
    r, h, t = float(params["radius"]), float(params["pitch"]), math.pi * float(params["turns"])
    a = np.array([r * math.cos(t), r * math.sin(t), h * t / (2 * math.pi)])      # end at t = +pi turns
    b = np.array([r * math.cos(-t), r * math.sin(-t), -h * t / (2 * math.pi)])   # end at t = -pi turns
    return float(np.linalg.norm(a - b))


def shape_topology(family: str, params: dict) -> dict:
    """Exact invariants of a fitted (or ground-truth) shape given its canonical describe() parameters.

    Returns b0, b1, b2, chi, genus (closed or bordered orientable surfaces; None otherwise), n_boundary
    (boundary circles of a surface, or endpoints of a curve), orientable, dim, manifold, homotopy class,
    and margin (in the parameters' length units).
    """
    p = params
    if family == "blob":
        # Gaussian null class: any level set (solid ellipsoid) is contractible; no topology change is near.
        return _result(1, 0, 0, 3, "point", INF)
    if family == "clusters":
        # k Gaussian balls: k contractible components; two merge when centroids come within ~2 sigma each.
        k = int(p["k"])
        return _result(k, 0, 0, 3, f"{k} points", _min_pairwise(p["centroids"]) - 4 * float(p["spread"]))
    if family == "polytope":
        # Vertex set of a polytope template (source Polytope family): V isolated points (+ small spread).
        # Source templates include 2D planar polygons (triangle, square, pentagon) and 3D polyhedra
        # (tetrahedron, octahedron, square_antiprism; neurogeom/shapes/pointsets.py:168-174).
        v = np.asarray(p["vertices"]).reshape(-1, 3)
        sub = str(p.get("subtype", ""))
        note = ("2D planar polygon template" if sub in ("triangle", "square", "pentagon")
                else "3D polyhedron template (convex hull boundary is a 2-sphere)" if sub
                else "convex hull of 3D templates is a 2-sphere; 2D templates are planar polygons")
        return _result(len(v), 0, 0, 0, f"{len(v)} points", _min_pairwise(v) - 4 * float(p["spread"]), note=note)
    if family == "line":
        # Segment: contractible curve with 2 endpoints; closing it needs its endpoints to meet.
        return _result(1, 0, 0, 1, "point", 2 * float(p["half_length"]), n_boundary=2)
    if family == "arc":
        r = float(p["radius"])
        if bool(p.get("closed", False)):
            # Closed circle S^1 (b1 = 1, chi = 0); the hole disappears when the radius shrinks to 0.
            return _result(1, 1, 0, 1, "circle", 2 * r)
        frac = float(p["extent_rad"]) / (2 * math.pi)
        # Open arc: contractible; it closes when its endpoint gap 2 r sin(pi (1 - frac)) reaches 0.
        return _result(1, 0, 0, 1, "point", 2 * r * math.sin(math.pi * (1 - frac)), n_boundary=2)
    if family == "ellipse":
        # Closed ellipse = S^1; the hole collapses when the minor axis 2 * min(a, b) reaches 0.
        minor = min(float(p["a"]), float(p["b"])) if "a" in p else float(p["b"])
        return _result(1, 1, 0, 1, "circle", 2 * minor)
    if family == "helix":
        h, turns = float(p["pitch"]), float(p["turns"])
        m = helix_end_gap(p)             # the gap between the two ends
        if turns > 1:
            m = min(m, abs(h))           # adjacent turns touching would turn the curve into a tube (b1 = 1)
        return _result(1, 0, 0, 1, "point", m, n_boundary=2)
    if family == "ringing":
        # c + sum_k a_k cos(k pi s) e_k on s in [0, 1] (source curves.py: Ringing.local); cos(pi s) is injective,
        # so the curve is embedded; endpoints s = 0, 1 differ by (2 a1, 0, 2 a3).
        return _result(1, 0, 0, 1, "point", 2 * math.hypot(float(p["a1"]), float(p["a3"])), n_boundary=2)
    if family in ("disc", "paraboloid"):
        # Filled ellipse / quadric patch over a disc: a disc (contractible, one boundary circle, genus 0).
        return _result(1, 0, 0, 2, "point", INF, n_boundary=1, genus=0)
    if family == "sphere":
        r = float(p["radius"])
        if bool(p.get("closed", False)):
            # Closed sphere S^2: b2 = 1 (one enclosed void), chi = 2, genus 0.
            return _result(1, 0, 1, 2, "sphere", 2 * r, genus=0)
        alpha = float(p["cap_half_angle_rad"])
        # Polar cap: a disc; it closes into a sphere when its opening (diameter 2 r sin(alpha)) shrinks to 0 as
        # alpha -> pi. A cap smaller than a hemisphere (alpha < pi/2) must first widen to the full diameter 2 r
        # before it can close, so its margin is taken as 2 r (preregistered rule: 2 r sin(max(alpha, pi/2))).
        return _result(1, 0, 0, 2, "point", 2 * r * math.sin(max(alpha, math.pi / 2)), n_boundary=1, genus=0)
    if family == "cone":
        r_bot = float(p["r_bot"])
        if r_bot > 0:
            # Lateral surface of a frustum (r_top = r_bot + dr >= r_bot > 0): an annulus, two boundary circles,
            # b1 = 1 (the loop around the axis); the hole closes when the narrow end shrinks to a point.
            return _result(1, 1, 0, 2, "circle", 2 * r_bot, n_boundary=2, genus=0)
        # Apex at r_bot = 0: a cone surface is a disc (one boundary circle); margin 0 by definition.
        return _result(1, 0, 0, 2, "point", 0.0, n_boundary=1, genus=0)
    if family == "torus":
        big = float(p["R"])
        small = big * float(p["ratio"])
        if small < big:
            # Ring torus T^2: (1, 2, 1), chi = 0, genus 1; changes when the tube collapses (r -> 0) or the
            # central hole closes (r -> R, horn torus).
            return _result(1, 2, 1, 2, "torus", min(2 * small, 2 * (big - small)), genus=1)
        if small == big:
            # Horn torus: the torus with one longitude pinched to a point, T^2 / C for an essential circle C. Cutting
            # T^2 along C gives a cylinder whose two boundary circles go to one point, so T^2 / C is S^2 with two
            # points identified, which is homotopy equivalent to S^2 v S^1 (Hatcher 2002, Example 0.8); not a
            # manifold at the centre.
            return _result(1, 1, 1, 2, "sphere v circle", 0.0, manifold=False, orientable=None)
        # Spindle torus (r > R): the generating circle crosses the axis, so the image is an outer "apple" and an
        # inner "lemon", each a 2-sphere, glued at the two axis points: S^2 v S^2 v S^1, (1, 1, 2), chi = 2. By
        # Alexander duality its two bounded complementary regions are its two voids (Hatcher 2002, Cor. 3.45).
        return _result(1, 1, 2, 2, "sphere v sphere v circle (self-intersecting spindle torus)", 0.0, manifold=False,
                       orientable=None, note="source caps ratio <= 0.95, so this does not occur")
    raise ValueError(f"unknown family {family!r}")


def has_hole(t: dict) -> bool:
    """A 1-cycle you can travel around exists in the fitted shape (b1 >= 1)."""
    return t["b1"] >= 1
