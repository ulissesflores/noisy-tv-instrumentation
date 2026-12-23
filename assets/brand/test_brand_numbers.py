# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers drawn in the README pictures to the declared data and the derived results.

Purpose
-------
Every figure on the banner, the cards and the chart is read by ``make_brand.py`` from
``data/measurements.json`` and ``output/results.json``. This test recomputes them from the code
and compares them with ``facts.json`` and with the text of the generated images.

How to run
----------
``python -m pytest`` from the repository root (``assets/brand`` is in ``testpaths``).

Status
------
Presentation checks; the analysis itself is locked by ``tests/``.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/noisy-tv-instrumentation
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(HERE))

import make_brand  # noqa: E402
from gap_intensity import ghost_gap_scenario  # noqa: E402
from noise_floor import noise_floor  # noqa: E402


def test_facts_come_from_the_code() -> None:
    """The picture numbers equal what ``code/`` computes, not just what the JSON says."""
    f = make_brand.measure()
    gap, intensity = ghost_gap_scenario()
    assert f["floor32"] == round(noise_floor(32), 3)
    assert f["floor384"] == round(noise_floor(384), 3)
    assert f["intensity"] == round(intensity, 2)
    assert f["floor32"] == round(gap, 3)


def test_crossing_dimension() -> None:
    """The dimension where ``1/sqrt(d)`` meets the strongest signal is the one drawn."""
    f = make_brand.measure()
    assert round(1 / f["decay"] ** 2) == f["crossing"]
    assert abs(f["crossing"] ** -0.5 - f["decay"]) < 0.001


def test_committed_facts_are_current() -> None:
    """``facts.json`` was regenerated after the last change of the data."""
    assert json.loads((HERE / "facts.json").read_text(encoding="utf-8")) == make_brand.measure()


def test_images_show_the_numbers() -> None:
    """Each language version prints the headline numbers in its own number format."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            cards = (HERE / f"cards-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for value in (f["floor32"], f["decay"]):
                assert make_brand.fmt(value, lang, 3) in cards
            assert make_brand.fmt(f["intensity"], lang, 2) in cards
            chart = (HERE / f"chart-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for value in (f["floor32"], f["decay"], f["importance"], f["floor384"]):
                assert make_brand.fmt(value, lang, 3) in chart


def test_committed_images_match_the_generator(tmp_path: Path) -> None:
    """Every committed SVG is byte-identical to what ``make_brand.py`` draws from the data."""
    names = make_brand.write_all(make_brand.SPEC, tmp_path, make_brand.measure())
    assert sorted(names) == sorted(p.name for p in HERE.glob("*.svg"))
    for name in names:
        assert (HERE / name).read_bytes() == (tmp_path / name).read_bytes(), name


def test_average_intensity_under_gaussian_error() -> None:
    """The README quotes the average trigger response to a zero-mean Gaussian error of one sigma.

    Closed form ``4 * (s / sqrt(2*pi) - s**2 / 2)`` for the trigger ``4*g*(1-g)`` that pays zero
    for a negative gap; it is a sensitivity figure, not an output of ``code/``.
    """
    import math

    s = make_brand.measure()["floor32"]
    assert round(4 * (s / math.sqrt(2 * math.pi) - s**2 / 2), 2) == 0.22
    share_above_one_sigma = 0.5 * math.erfc(1 / math.sqrt(2))
    assert round(share_above_one_sigma, 2) == 0.16
