# Provenance hash chain

**chain_hash:** `fd244a140d2d452498a39b7583347de3c2bc5ecaf857857b5adfc43d5e2e04d9`

Recompute and compare with: `python make_provenance.py --verify`

## Hashed (the claim depends on these bytes)

| File | SHA-256 |
|---|---|
| `code/gap_intensity.py` | `0bac16d27d151340a28828cbeb5abebf931937eee156ae2b1c312c79d294a3d9` |
| `code/noise_floor.py` | `324a53b5d8c8fa5dc6309f48e5cba03f5e201cff57b50741de5da4de5e77e727` |
| `code/requirements.txt` | `a83a2a4ed7ab2e022b9b8a83cfa2b8cf52cc243006c597e8b96f90a8365590ac` |
| `data/PREREGISTRATION.md` | `b7ea5c7dcee5a5718897009475f0264842927199f87e7e0482a87232ad1c9750` |
| `data/measurements.json` | `ffb9d97abafa8743df8e598057742b80889ef4b5623aff44ce211b06d51840d7` |
| `output/results.json` | `06ed40ab9734adf0f9cd5abe1e7c2e5e132f2f6fd1472c0542e9edcc77fc1bdd` |
| `tests/test_determinism.py` | `e80fed45a51237fbef6c469975e000bd1c05d95b53fb657c67a3dbcd63271b12` |
| `tests/test_gap_intensity.py` | `288b89d51d7a53576cbdb2fa8a6e1db9d61eb98eb285d55239d40421fb914d56` |
| `tests/test_measurements.py` | `f1e5701c850fe8a9ee93207250108d87aec3727a72717a004a933653091253ed` |
| `tests/test_noise_floor.py` | `6e148760c119c4b6445a8979c096f9245972d8432d06a62384a636c953d6c3c6` |

## Informational (NOT hashed)

- Generated: 2026-12-22
- Python: 3.13.9 on Darwin arm64
- Figures (`output/figures/`) and `requirements.lock` are excluded so the
  chain survives machine and renderer changes; results are what is sealed.
