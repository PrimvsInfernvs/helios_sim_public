# Kabeiroi DR4 v1.0 ? Engineering Specification & End-User License Agreement (EULA)
**Provider:** Kabeiroi Initiative, LLC (Tennessee, USA)

## 1. Binary Flight Record Layout (`*.bin`, 32 Bytes/Star, Little-Endian `<Qfffff`)
| Offset | Bytes | Type | Field | Description |
|---:|---:|---|---|---|
| 0 | 8 | `uint64` | `source_id` | Official ESA Gaia DR4 unique source identifier |
| 8 | 4 | `float32` | `ux` | Barycentric ICRS unit vector X at Epoch `J2027.0` |
| 12 | 4 | `float32` | `uy` | Barycentric ICRS unit vector Y at Epoch `J2027.0` |
| 16 | 4 | `float32` | `uz` | Barycentric ICRS unit vector Z at Epoch `J2027.0` |
| 20 | 4 | `float32` | `phot_g_mean_mag` | Mean Gaia G-band magnitude |
| 24 | 4 | `float32` | `bp_rp` | Gaia `BP - RP` color index for silicon QE passband transform |

## 2. End-User License Agreement (EULA) & Warranty Disclaimer
1. **Academic License:** Grants a non-exclusive, non-transferable license to the purchasing university laboratory or non-profit research group for academic simulation, algorithm benchmarking, and non-commercial research.
2. **Commercial Single-Program License:** Grants a non-exclusive, non-transferable license to the purchasing organization for internal R&D, hardware-in-the-loop simulation, and onboard spacecraft flight software for a single spacecraft mission or constellation program.
3. **Redistribution Prohibited:** Licensee may not resell, sublicense, or publicly redistribute raw or derivative catalog tables.
4. **AS-IS TECHNICAL DATA DISCLAIMER:** Catalog datasets are provided "AS IS" without warranty of merchantability or fitness for a particular flight mission. Licensee is solely responsible for independent sensor-in-the-loop qualification prior to orbital flight operations.
