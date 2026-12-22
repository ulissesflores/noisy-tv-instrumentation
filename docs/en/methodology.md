# Methodology

## What is measured

Two quantities, both dimensionless:

1. **Cosine noise floor** — standard deviation of the cosine similarity between pairs of
   independent random unit vectors in dimension `d` (a null model: the spread between
   unrelated vectors, not the error of repeating one observation). Theory: exactly
   `1/sqrt(d)` for isotropic vectors. Computed by
   `code/noise_floor.py` over 20,000 pairs with a fixed seed: `0.177` at `d=32` and
   `0.051` at `d=384`.
2. **Ghost gap** — a one-sigma sensitivity scenario for a Goldilocks curiosity trigger
   (`4*g*(1-g)`): true coverage of 1.0 (nothing left to learn) read with an error of
   1 sigma of the `d=32` noise floor, so `g = sigma` by construction. Result: `g = 0.177` ->
   intensity `0.58` of a 1.0 maximum (`code/gap_intensity.py`). It is the response to a
   chosen error, not an observed behaviour: with a zero-mean Gaussian error of 0.177 the
   average intensity is about 0.22 and the trigger pays nothing half of the time.

## Provenance of the real-system numbers

The values `0.177`/`0.050` (hash embedder at `d=32`, ONNX model at `d=384`), the ranking
signals `0.108` (one full day of memory decay) and `0.100` (one point of importance), and
the sampling temperature `0.8` come from the calibration of **daimon**, a private project
by the author. The original code is not published; this repository contains only minimal
rewrites that preserve the logic and reproduce the numbers, plus the measured data with
verification dates (`data/measurements.json`).

## Declared limits

- The numpy demo uses random Gaussian vectors — the ideal case of the theory. Real text
  embeddings are anisotropic; the daimon floor (0.177 at d=32) matches the theory by
  construction of its hash embedder, not by universal accident.
- The ghost-gap scenario is a one-sigma example, not the most benign case and not a typical
  one. Under a zero-mean Gaussian error a downward error of one sigma or more occurs about
  16% of the time; this repository does not model the real coverage-error distribution.
- The cosine of independent unit vectors is bounded and only approximately Gaussian (its
  density is proportional to `(1 - x^2)^((d-3)/2)`); the Gaussian reading is an
  approximation for the isotropic null.
- The comparison between the 0.177 spread and the two ranking signals assumes they sit on
  the same scale; the private scoring formula is not published, so this is declared, not
  shown here.
