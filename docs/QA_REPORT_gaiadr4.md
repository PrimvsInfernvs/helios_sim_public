# Kabeiroi Initiative, LLC ? ESA Gaia DR4 Star-Tracker QA Report (v1.0)

**Release:** `gaiadr4` (Reference Epoch `J2017.5` ? Propagated Epoch `J2027.0`)  
**Conditioning & 6D Propagation Runtime:** `0.207 s`

## 1. Astrometric & Photometric Conditioning Audit
- **Raw Sources Evaluated:** 200,000
- **Flight-Qualified Stars Retained:** 101,751 (50.88%)
- **Total Rejected:** 98,249 (49.12%)
  - RUWE Photocenter Wobble (`ruwe > 1.25`): 46,451
  - Photometric Variability (`VARIABLE`): 33,839
  - Missing Kinematics / Position Error (`> 1.0 mas`): 17,952
  - Flux Instability / Bright-End Saturation: 6
  - Missing `BP-RP` Passband Color: 1

## 2. 6D Barycentric Cartesian Propagation (`J2017.5` ? `J2027.0`)
- **Median 3D Angular Shift:** `0.1707"`
- **Maximum 3D Angular Shift:** `98.8128"`

## 3. Head-to-Head Baseline Comparison: Gaia DR3 vs. Gaia DR4
| Metric | Gaia DR3 (`J2016.0` ? `J2027.0`) | Gaia DR4 (`J2017.5` ? `J2027.0`) |
| :--- | :---: | :---: |
| **Observation Baseline** | 34 months | **66 months** |
| **Noise / Binary / Variable Rejection Rate** | 21.48% | **49.12%** |
| **Median 3D Proper-Motion Shift** | `0.2527"` | **`0.1707"`** |
| **Max 3D Proper-Motion Shift** | `77.6884"` | **`98.8128"`** |

## 4. Artifact Checksums (SHA-256)
| Tier | Format | Stars | Size (MB) | SHA-256 |
| :--- | :--- | ---: | ---: | :--- |
| **Tier 1 CubeSat (`G <= 8.5`)** | Parquet (ZSTD) | 50,183 | 9.190 | `a0e99b72bf94017a2b0976075dbaf6a34bb7ca933f7fd88658d95d08c0cf6496` |
| **Tier 1 CubeSat (`G <= 8.5`)** | SQLite (Indexed) | 50,183 | 12.423 | `1091633c4835b3fbf44b874b85e2f0a07481a3b46ea9a7ec2e59988833611496` |
| **Tier 1 CubeSat (`G <= 8.5`)** | Embedded Binary (`.bin`) | 50,183 | 1.405 | `697d7709f773e1bc92503c36f9e533c8481b7fc8de9dabbb9849998c76aa881a` |
| **Tier 2 SmallSat (`G <= 10.0`)** | Parquet (ZSTD) | 101,751 | 18.639 | `6e615415005d6b5f54f4af7b07fccd48be9193f38ce92534e2cdc5e0a09aae43` |
| **Tier 2 SmallSat (`G <= 10.0`)** | SQLite (Indexed) | 101,751 | 25.248 | `9bf2c37a9f3de2c6bcf7370d8d4df83de3cc585f2f637a3b9d9ac081554a633d` |
| **Tier 2 SmallSat (`G <= 10.0`)** | Embedded Binary (`.bin`) | 101,751 | 2.849 | `72e332608efc99f8d6e3c4525aa52c473f755287869e424492b754f34c251a86` |

*Attribution: Data derived from European Space Agency (ESA) mission Gaia (ESA/Gaia/DPAC).*
