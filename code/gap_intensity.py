"""Ghost-gap demo: a curiosity trigger fed a gap that is only a noise-floor-sized error.

``gap_intensity`` is a minimal rewrite of the daimon's knowledge-gap trigger —
the classic Goldilocks form ``4*g*(1-g)``, maximal at intermediate gaps, zero
at both extremes. Feed it a gap fabricated entirely by the ``d=32`` embedding
noise floor (``sigma = 0.177``, see ``noise_floor.py``) and an agent with
literally nothing left to learn reads 0.58 out of a 1.0 maximum. The gap is injected
(``1 - (1 - sigma)``), so 0.58 is the response to an error of one sigma chosen by the
scenario: a one-sigma example, not the most benign case and not a typical intensity.
:func:`ghost_gap_expected` gives the average and the odds under a zero-mean Gaussian error.
"""

import math
from statistics import NormalDist

SIGMA_D32 = 0.177
"""Measured cosine noise floor at d=32 (see data/measurements.json)."""


def gap_intensity(gap: float) -> float:
    """Map a knowledge gap to a curiosity intensity (Goldilocks curve).

    Parameters
    ----------
    gap : float
        Knowledge gap ``g`` as read by the instrument, expected in ``[0, 1]``.

    Returns
    -------
    float
        ``4*g*(1-g)`` — peaks at 1.0 for ``g = 0.5``; 0.0 at both extremes
        and for any ``g`` outside ``[0, 1]``.
    """
    return 4.0 * gap * (1.0 - gap) if 0.0 <= gap <= 1.0 else 0.0


def ghost_gap_scenario(sigma: float = SIGMA_D32) -> tuple[float, float]:
    """Compute the one-sigma example: full coverage minus one sigma of noise.

    Parameters
    ----------
    sigma : float, optional
        Cosine noise floor of the embedder feeding the coverage estimate.

    Returns
    -------
    tuple of float
        ``(gap, intensity)`` — the ghost gap fabricated by noise alone and
        the curiosity intensity the trigger pays for it.
    """
    true_coverage = 1.0
    read_coverage = true_coverage - sigma
    gap = 1.0 - read_coverage
    return gap, gap_intensity(gap)


def ghost_gap_expected(sigma: float = SIGMA_D32, threshold: float = 0.58) -> dict[str, float]:
    """Average intensity and odds when the coverage error is zero-mean Gaussian.

    Only a downward error creates a gap (``g = sigma * Z`` with ``Z`` standard normal);
    an upward error gives ``g <= 0`` and zero intensity.

    Parameters
    ----------
    sigma : float, optional
        Standard deviation of the coverage error.
    threshold : float, optional
        Intensity whose probability of being reached or exceeded is reported.

    Returns
    -------
    dict of str to float
        ``mean`` (expected intensity), ``p_zero`` (probability the trigger pays nothing)
        and ``p_at_least`` (probability the intensity is at least ``threshold``).
    """
    normal = NormalDist()
    tail = 1.0 - normal.cdf(1.0 / sigma)  # P(g > 1), the second zero region (about 1e-8)
    mean = 4.0 * sigma * normal.pdf(0.0) - 2.0 * sigma**2
    # the clamp to zero above g = 1 changes the mean by less than 1e-6 at sigma = 0.177
    low = (1.0 - math.sqrt(1.0 - threshold)) / 2.0
    high = 1.0 - low
    return {
        "mean": mean,
        "p_zero": normal.cdf(0.0) + tail,
        "p_at_least": (1.0 - normal.cdf(low / sigma)) - (1.0 - normal.cdf(high / sigma)),
    }


def main() -> None:
    """Print the ghost-gap scenario at the measured d=32 noise floor."""
    gap, intensity = ghost_gap_scenario()
    print(f"ghost gap        = {gap:.3f}")
    print(f"curiosity signal = {intensity:.2f}  (max = 1.0)")


if __name__ == "__main__":
    main()
