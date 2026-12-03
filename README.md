# Helios Sim & Kabeiroi DR4 v1.0
**Flight-Conditioned ESA Gaia DR4 Star-Tracker Reference Catalogs (`Epoch J2027.0`)**  
*Engineered by Kabeiroi Initiative, LLC*

`Helios Sim` turns raw **ESA Gaia DR4 (`J2017.5`)** survey data into flight-qualified onboard star-tracker reference catalogs propagated in 6D barycentric phase space to **`Epoch J2027.0`**.

## Conditioning Pipeline & DR4 vs. DR3 Audit
Every catalog passes a 7-stage deterministic filter (`ruwe <= 1.25`, `non_single_star == 0`, `astrometric_excess_noise_sig <= 2.0`, `phot_variable_flag != 'VARIABLE'`, G-band flux stability `< 2%`, and `BP-RP` passband completeness) followed by full 6D ICRS Cartesian propagation:

| Benchmark Metric | Gaia DR3 (`J2016.0` -> `J2027.0`) | Gaia DR4 (`J2017.5` -> `J2027.0`) |
| :--- | :---: | :---: |
| **Observation Baseline** | 34 months | **66 months** |
| **Noisy / Binary / Variable Rejection Rate** | 21.48% | **49.12%** |
| **Median 3D Angular Shift** | `0.2527"` | **`0.1707"`** |
| **Max 3D Angular Shift** | `77.6884"` | **`98.8128"`** |
| **6D Propagation Runtime (101k+ stars)** | `1.753 s` | **`0.207 s`** |

- **QA Report & SHA-256 Manifests:** [`docs/QA_REPORT_gaiadr4.md`](docs/QA_REPORT_gaiadr4.md)
- **Engineering Spec & EULA:** [`docs/KABEIROI-DR4-SPEC-v1.0.md`](docs/KABEIROI-DR4-SPEC-v1.0.md)
- **Automated Verification Suite:** [`scripts/verify_kabeiroi_dr4.py`](scripts/verify_kabeiroi_dr4.py)

## Free Evaluation Slice (`KRD-DR4-EVAL v1.0`)
Download the free **15-deg Orion Cone Evaluation Slice** (`Parquet` + `SQLite` + verifier) from **[GitHub Releases](https://github.com/PrimvsInfernvs/helios_sim_public/releases)**.

## Commercial & Academic Catalog Tiers (`Epoch J2027.0`)
| Tier | Magnitude Limit | Formats Included | Academic | Commercial |
| :--- | :---: | :--- | :---: | :---: |
| **Tier 1 — Core CubeSat** | `G <= 8.5` | Parquet, SQLite, 28-byte `.bin`, QA + SHA-256 | **$149** | **$499** |
| **Tier 2 — High-Sensitivity SmallSat** | `G <= 10.0` | Parquet, SQLite, 28-byte `.bin`, QA + SHA-256 | **$299** | **$1,199** |
| **Tier 3 — Deep Optical Nav** | `G <= 11.5` | Parquet, SQLite, QA + SHA-256 | **$599** | **$2,499** |

- **Storefront & Checkout:** [Kabeiroi Initiative, LLC Storefront](https://sites.google.com/view/kabeiroiinitiative/home)
- **University Purchase Orders (POs), W-9 & Custom Mission Epochs:** Available upon request.

*Attribution: Data derived from European Space Agency (ESA) mission Gaia (ESA/Gaia/DPAC).*