# Provenance hash chain

**chain_hash:** `0b7c6f868ea0b23916d9968915063f603909ae20adc7d05044ee0aae836f0d42`

Recompute and compare with: `python make_provenance.py --verify`

## Hashed (the claim depends on these bytes)

| File | SHA-256 |
|---|---|
| `code/gap_intensity.py` | `b924e17122aec9c92f1cd2522f6f6aa09beeb38998f06748009ba625a1df4e95` |
| `code/noise_floor.py` | `324a53b5d8c8fa5dc6309f48e5cba03f5e201cff57b50741de5da4de5e77e727` |
| `code/requirements.txt` | `a83a2a4ed7ab2e022b9b8a83cfa2b8cf52cc243006c597e8b96f90a8365590ac` |
| `data/PREREGISTRATION.md` | `b7ea5c7dcee5a5718897009475f0264842927199f87e7e0482a87232ad1c9750` |
| `data/measurements.json` | `ffb9d97abafa8743df8e598057742b80889ef4b5623aff44ce211b06d51840d7` |
| `output/results.json` | `06ed40ab9734adf0f9cd5abe1e7c2e5e132f2f6fd1472c0542e9edcc77fc1bdd` |
| `tests/test_determinism.py` | `e80fed45a51237fbef6c469975e000bd1c05d95b53fb657c67a3dbcd63271b12` |
| `tests/test_gap_intensity.py` | `94108e382dc8e890adf4a34218e2900266a081a114369dab2a7c12cd408726ca` |
| `tests/test_measurements.py` | `f1e5701c850fe8a9ee93207250108d87aec3727a72717a004a933653091253ed` |
| `tests/test_noise_floor.py` | `6e148760c119c4b6445a8979c096f9245972d8432d06a62384a636c953d6c3c6` |

## Informational (NOT hashed)

- Generated: 2026-12-22
- Python: 3.13.9 on Darwin arm64
- Figures (`output/figures/`) and `requirements.lock` are excluded so the
  chain survives machine and renderer changes; results are what is sealed.
