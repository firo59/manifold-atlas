"""Finite-difference gradient checker (Stage 0 build).

This module is a **stub**. Filling in the bodies is the Stage 0 🔧 Build. Once
finished it becomes a reusable tool: Stage 4 uses it to verify hand-written
backpropagation against a numerical reference (see the build dependency map in
PROGRESS.md).

The idea
--------
For a scalar function ``f: R^n -> R`` the partial derivative along coordinate
``i`` is approximated by the **central difference**::

    df/dx_i  ≈  ( f(x + eps * e_i) - f(x - eps * e_i) ) / (2 * eps)

Central differences have O(eps^2) error versus O(eps) for the one-sided
version, so they make a far tighter check. You then compare this numerical
gradient against an analytically-derived one and assert they agree to within a
tolerance, using a *relative* error so the test is scale-invariant::

    rel_error = |analytic - numerical| / max(|analytic| + |numerical|, eps)

Done when (Stage 0): your numerical gradient matches a hand-derived analytical
gradient to within tolerance (a common bar for a correct gradient in float64 is
rel_error < 1e-7).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np

# A scalar-valued function of an array, e.g. a loss(params) closure.
ScalarFn = Callable[[np.ndarray], float]
GradFn = Callable[[np.ndarray], np.ndarray]


@dataclass
class GradCheckResult:
    """Outcome of a gradient check. (Scaffold — your code populates it.)"""

    max_rel_error: float
    passed: bool
    tol: float


def numerical_gradient(f: ScalarFn, x: np.ndarray, eps: float = 1e-5) -> np.ndarray:
    """Approximate ∇f(x) by central finite differences.

    Parameters
    ----------
    f : callable
        Scalar function of an array ``x``.
    x : np.ndarray
        Point at which to estimate the gradient. Should not be mutated.
    eps : float
        Step size. Too large → truncation error; too small → floating-point
        cancellation. ~1e-5 is a sane default in float64.

    Returns
    -------
    np.ndarray
        Array shaped like ``x`` holding the per-coordinate estimate.

    Notes
    -----
    TODO (Stage 0): perturb each coordinate of a *copy* of ``x`` by ±eps,
    evaluate ``f``, and assemble the central-difference estimate. Iterate over
    every element (``np.nditer`` with ``op_flags=['readwrite']`` is one clean
    way) and restore each coordinate before moving to the next.
    """
    raise NotImplementedError(
        "Stage 0 build: implement central-difference numerical_gradient."
    )


def check_gradient(
    f: ScalarFn,
    grad_f: GradFn,
    x: np.ndarray,
    eps: float = 1e-5,
    tol: float = 1e-7,
) -> GradCheckResult:
    """Compare an analytical gradient ``grad_f`` against the numerical one.

    TODO (Stage 0): call :func:`numerical_gradient`, compute the relative error
    against ``grad_f(x)`` (see the module docstring for the formula), and return
    a :class:`GradCheckResult`. Decide what ``passed`` means in terms of
    ``max_rel_error`` and ``tol``.
    """
    raise NotImplementedError("Stage 0 build: implement check_gradient.")
