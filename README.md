<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="noisy-tv-instrumentation: at 32 dimensions the noise of a cosine similarity (0.177) is larger than the signals it ranks (0.108, 0.100)." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**The noise between unrelated vectors falls as 1/sqrt(d). At 32 dimensions it is 0.177, larger than the two ranking signals of an agent's memory score; as a one-sigma read it makes a curiosity trigger pay 0.58 of its maximum.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21764607-0f766e)](https://doi.org/10.5281/zenodo.21764607)
[![CI](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml)
![code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-0f766e)
![data and docs: CC BY 4.0](https://img.shields.io/badge/data%20%26%20docs-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![sealed SHA-256 chain](https://img.shields.io/badge/seal-SHA--256_chain-0f766e)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18545/badge)](https://www.bestpractices.dev/projects/18545)

</div>

> [!NOTE]
> **Errata, 2026-12-22.** Wording of the published 1.0.0 that said more than the code supports (the "most benign scenario", "measurement noise", "every number is a test assertion") is corrected here; no number changes. See [`ERRATA.md`](ERRATA.md).

> [!IMPORTANT]
> **Result.** In a simulation of independent random unit vectors (seed 0, 20,000 pairs per dimension) the spread of the
> cosine similarity is **0.177 at 32 dimensions** and **0.051 at 384**, the `1/sqrt(d)` law. Taking the two ranking
> signals of a private agent's memory score as declared (**0.108** for one day of decay, **0.100** for one point of
> importance), the 32-dimension noise is larger than both. Read as a one-sigma error in the coverage estimate of a
> Goldilocks curiosity trigger, it yields a gap of 0.177 and **0.58 of the maximum intensity** for an agent that has
> nothing left to learn. That last number is a conditional scenario, not an observation: see "How to read these
> numbers" before quoting it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="0.177, noise floor of a cosine similarity at 32 dimensions; 0.108, the strongest signal it has to beat; 0.58 of 1.0, curiosity fabricated by noise alone in the one-sigma scenario; d=86, dimension at which the noise floor falls to the level of that signal." src="assets/brand/cards-en-light.svg" width="100%">
</picture>

Execution-verified companion of the article
[*Noisy-TV em agentes LLM*](https://ulissesflores.com/artigos/noisy-tv-agentes) (in Portuguese; Ulisses Flores, 2026).
The paper that grew out of it has its own replication package,
[`noisy-tv-measurement-channel`](https://github.com/ulissesflores/noisy-tv-measurement-channel), with the clean-room
harness, the pre-registration, the audit of eight deployed agent-memory systems and the calibration tool. This
repository keeps the first computation: the noise floor, the scaling law and the one-sigma scenario.

## How to read these numbers

Four things the pictures do not say by themselves:

| Number | What it is | What it is not |
|---|---|---|
| 0.177 and 0.051 | The standard deviation of the cosine between **independent** random unit vectors (a null model), computed here by `code/noise_floor.py` | Repeated-measurement error. A deterministic embedder gives the same cosine every time it embeds the same text; the repository never measures the same pair twice |
| 0.58 | The trigger `4*g*(1-g)` applied to a gap that is **set equal to one sigma** (`code/gap_intensity.py`: `gap = 1 - (1 - sigma)`) | An observed intensity. With a zero-mean Gaussian error of 0.177 the **average** intensity is about 0.22, the trigger pays nothing half of the time and reaches 0.58 or more about 16% of the time (closed form, checked in [`assets/brand/test_brand_numbers.py`](assets/brand/test_brand_numbers.py)) |
| 0.108 and 0.100 | Ranking signals of a private memory system, **declared** in [`data/measurements.json`](data/measurements.json) with a verification date | Re-runnable here: the code, the scoring formula and the calibration samples are not published, so whether a 0.177 cosine spread is on the same scale as these scores is not established by this repository |
| `1/sqrt(d)` | Exact for independent isotropic unit vectors | A law for every embedder. Real text embeddings are anisotropic and can have a larger spread; whether a given embedder does is an empirical question this repository does not answer |

The crossing with the strongest signal is d=86 (`1/sqrt(d) = 0.108`); with the second signal it is d=100. The 384
dimensions of the second run are a configuration that was tested, not a threshold.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="Noise floor against the signals it ranks: 0.177 at 32 dimensions, 0.108 and 0.100 for the two ranking signals, 0.051 at 384 dimensions." src="assets/brand/chart-en-light.svg" width="100%">
</picture>

## What this contributes

1. **A computable null model** of the noise floor of cosine similarity (the `1/sqrt(d)` scaling) and of how a
   Goldilocks trigger responds to a one-sigma gap, re-derived from scratch on every run and pinned by tests.
2. **A declared calibration** of one real memory-ranking system, with the number, its method, its source and its
   verification date ([`data/measurements.json`](data/measurements.json)). It is evidence by declaration, not by
   re-execution.
3. **A bridge bibliography** between two literatures that, in a dated search (2026-08-01, not reproducible bit for
   bit), did not cite each other: classic noisy-TV (reinforcement learning) and the instrumentation of LLM-agent
   intrinsic motivation ([`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md)). The audit of eight deployed systems belongs to
   `noisy-tv-measurement-channel`.

## At a glance

| Question | Answer |
|---|---|
| Headline numbers | `0.177` (d=32) · `0.051` (d=384) · crossing d=86 and d=100 · one-sigma scenario `0.58`, average under Gaussian error about `0.22` |
| Reproducibility | deterministic at the published precision (seed 0, three decimals); one entry point, `run_all.py` |
| Tests | 12 in `tests/` (reproduced values, scaling law, determinism, code against data) and 5 in `assets/brand/` (the numbers drawn here) |
| Integrity | one `chain_hash` over 10 files ([`output/hash-chain.md`](output/hash-chain.md)); see "Integrity" for what it leaves out |
| Pre-registration | draft predictions and a gate, [`data/PREREGISTRATION.md`](data/PREREGISTRATION.md); the draft itself says it is not yet binding |
| Status | v1.0.0, archived on Zenodo, concept DOI [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607) |

## Quick start

```bash
git clone https://github.com/ulissesflores/noisy-tv-instrumentation.git && cd noisy-tv-instrumentation
pip install -r code/requirements.txt pytest
python make_provenance.py --verify   # check the committed seal first
python run_all.py                    # recompute, test, reseal, verify
```

![Terminal recording: the seal is verified, then run_all.py recomputes the numbers, runs the tests and verifies again.](assets/demo/verify-light.gif)

Expected output of the second command:

```text
[1/3] results.json written: {'d32': 0.177, 'd384': 0.051} / {'sigma_input': 0.177, 'gap': 0.177, 'intensity': 0.58}
[2/3] test suite green
[3/3] provenance chain built and verified
```

`run_all.py` **rebuilds** the seal before it verifies it, so run `--verify` first: a rebuilt seal always agrees with
itself.

## Results (seed 0, 20,000 pairs per dimension)

| Quantity | Value | Where it comes from |
|---|---|---|
| Cosine noise floor, d=32 | **0.177** | `code/noise_floor.py` (simulation); the private hash embedder was declared at the same value |
| Cosine noise floor, d=384 | **0.051** | simulation; the private ONNX model was declared at 0.050 |
| Ranking signal: one day of memory decay | 0.108 | declared calibration (frozen evidence) |
| Ranking signal: one point of importance | 0.100 | declared calibration (frozen evidence) |
| Ghost gap at full coverage, one sigma, d=32 | **0.177 -> intensity 0.58** | `code/gap_intensity.py`, by construction |
| Crossing: floor = signal | d = 86 (0.108), d = 100 (0.100) | `1/sqrt(d)` |

![Noise floor against dimension](output/figures/fig1-noise-floor.png)

*Figure 1. Labels in English. Regenerated by [`scripts/make_figures.py`](scripts/make_figures.py), one claim per figure.*

## What is and is not claimed

- **Claimed:** the `~1/sqrt(d)` spread of the cosine between independent isotropic unit vectors, reproduced here; that
  at d=32 it exceeds the two declared ranking signals; that a Goldilocks trigger fed a one-sigma gap pays 0.58 of its
  maximum. The arithmetic is re-derived here.
- **Not claimed:** that real text embeddings behave like isotropic Gaussian vectors; that the spread between
  unrelated texts is the run-to-run error of any embedder; that 0.58 is a typical or expected intensity; that any
  published agent framework is broken. The prior-art scan shows a pattern used without noise treatment in the search it
  covers, which is the gap the paper addresses.
- **Frozen, not re-runnable:** the in-situ measurements of the private system, the prior-art scan and the sampling
  temperature (0.8). See the two-seals contract in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Known limits

| Limit | Effect on a reader |
|---|---|
| The computed spread is between independent vectors, not repeated observations of one quantity | The 0.177 is a null-model spread; it becomes measurement error only if an embedder is itself noisy, which a deterministic one is not |
| The ghost gap is set to one sigma by construction | 0.58 is a sensitivity example, not a measured behaviour; the average is about 0.22 |
| The two ranking signals and the 0.177 and 0.050 of the private system are declared | The ordering "noise above signal" depends on both being on the same scale, which is not shown here |
| The scaling law needs isotropy | An embedder whose vectors live in a low-dimensional subspace has a larger spread than `1/sqrt(d)` |
| Tests in `tests/` lock the reproduced values, the ordering of the two signals and determinism | They do not assert the declared values. The tests of `assets/brand/` tie 0.108 and 0.100 to the pictures, but the private ONNX value 0.050 and the temperature 0.8 are asserted nowhere: changing them leaves the suite green |
| The pre-registration is a draft | Its own text says the predictions become binding when sealed in the first tagged release and its amendment log still says "not yet binding"; sample sizes and tolerances are not specified |
| Environment | Recorded with Python 3.14.6 and numpy 2.4.6 ([`requirements.lock`](requirements.lock)); the guarantee is repeatability at three decimals, not bitwise equality across platforms |

## Integrity

One `chain_hash` seals **10 files**: `code/*.py` (2), `code/requirements.txt`, `tests/*.py` (4), `data/measurements.json`,
`data/PREREGISTRATION.md` and `output/results.json`. It does **not** cover `run_all.py`, `make_provenance.py`,
`scripts/make_figures.py`, `pyproject.toml`, this README, the documentation, the workflows, the figures, the pictures of
this page, or `requirements.lock`. The seal proves that those 10 files have not changed since sealing; it does not prove
their historical date (no external timestamp).

```bash
python make_provenance.py --verify   # OK: chain_hash verified
```

CI ([`ci.yml`](.github/workflows/ci.yml)) verifies the committed chain, replays the replication on Python 3.11 and 3.12,
and runs the linters in a separate job.

## Repository layout

```text
run_all.py            single-entry replication: results -> tests -> provenance
make_provenance.py    build and verify the SHA-256 chain (output/hash-chain.md)
code/                 noise_floor.py, gap_intensity.py, requirements.txt
data/                 measurements.json (declared numbers), PREREGISTRATION.md (draft)
tests/                12 tests: published numbers, scaling law, determinism, code against data
scripts/              make_figures.py (figures as code, claim-mapped)
assets/               README banner, cards, chart (assets/brand) and recordings (assets/demo), made by code
output/               results.json, hash-chain.md, provenance.json, figures/
docs/                 methodology and reproducibility in en and pt-BR, decisions (adr/), community texts
REPRODUCIBILITY.md    two-seals contract and both replication tracks
BIBLIOGRAPHY.md       the two literatures and the prior-art scan
```

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (report
vulnerabilities privately) · code under [Apache-2.0](LICENSE), data, figures and documentation under
[CC BY 4.0](LICENSES/CC-BY-4.0.txt); attribution details in [`NOTICE`](NOTICE).

## Author

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Citation

```bibtex
@software{flores_noisy_tv_instrumentation_2026,
  author    = {Flores, Carlos Ulisses},
  title     = {{The Noisy TV in the Instrument: measurement-noise capture
               in the intrinsic-motivation instrumentation of LLM agents}},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.21764607},
  version   = {1.0.0},
  url       = {https://github.com/ulissesflores/noisy-tv-instrumentation},
  orcid     = {0000-0002-6034-7765}
}
```

The DOI above is the **concept DOI**: it always resolves to the latest version. To pin the exact contents you read,
cite the version DOI of that release instead, listed on the Zenodo record. Machine-readable metadata:
[`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json).

## Anchor references

Burda et al. 2018 (arXiv:1808.04355, the noisy-TV experiment) · Mavor-Parker et al., ICML 2022 (arXiv:2102.04399) ·
Oudeyer & Kaplan 2007 (doi:10.3389/neuro.12.006.2007) · Schmidhuber 2008 (arXiv:0709.0674). Full map:
[`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md).
