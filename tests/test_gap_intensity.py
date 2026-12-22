"""The Goldilocks trigger behaves as documented — including the ghost gap."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from gap_intensity import gap_intensity, ghost_gap_expected, ghost_gap_scenario  # noqa: E402


def test_peak_at_intermediate_gap():
    """Curiosity is maximal (exactly 1.0) at g = 0.5."""
    assert gap_intensity(0.5) == 1.0


def test_zero_at_both_extremes():
    """Nothing-to-learn (g=0) and incomprehensible (g=1) both yield zero."""
    assert gap_intensity(0.0) == 0.0
    assert gap_intensity(1.0) == 0.0


def test_zero_outside_domain():
    """Values outside [0, 1] are clamped to zero, not extrapolated."""
    assert gap_intensity(-0.2) == 0.0
    assert gap_intensity(1.3) == 0.0


def test_ghost_gap_pays_more_than_half_maximum():
    """The d=32 noise floor alone buys 0.58 of a 1.0 maximum."""
    gap, intensity = ghost_gap_scenario()
    assert round(gap, 3) == 0.177
    assert round(intensity, 2) == 0.58


def test_ghost_gap_is_a_one_sigma_example_not_a_typical_intensity():
    """Under zero-mean Gaussian error the average is about 0.22 and half the time it pays zero."""
    expected = ghost_gap_expected()
    assert round(expected["mean"], 2) == 0.22
    assert round(expected["p_zero"], 2) == 0.50
    assert (
        round(expected["p_at_least"], 2) == 0.16
    )  # reaching 0.58 takes an error of about one sigma
    assert expected["mean"] < 0.58 / 2


def test_ghost_gap_expected_handles_large_sigma_and_rejects_bad_input():
    """The closed form stays a probability model for any sigma (truncated above g = 1)."""
    wide = ghost_gap_expected(sigma=1.0, threshold=1.0)
    assert 0.0 <= wide["mean"] <= 1.0
    assert 0.0 <= wide["p_at_least"] <= 1.0 - wide["p_zero"]
    for bad in ({"sigma": 0.0}, {"threshold": 0.0}, {"threshold": 1.5}):
        try:
            ghost_gap_expected(**bad)
        except ValueError:
            continue
        raise AssertionError(bad)


def test_registered_p2_bound_at_d384():
    """Prediction P2: raising the embedder to d=384 drops the one-sigma intensity below 0.20."""
    assert gap_intensity(0.051) < 0.20
