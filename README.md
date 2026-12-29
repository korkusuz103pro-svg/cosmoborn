# Cosmoborn `v4.1.0` — TÜBİTAK Final Edition

**English** | [Türkçe](README.tr.md)

[![Release](https://img.shields.io/badge/release-v4.1.0-26E6CB?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![Platform](https://img.shields.io/badge/Windows-10%2F11%20x64%20Portable-4F8CFF?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![JPL DE440](https://img.shields.io/badge/NASA%20JPL%20DE440-45%2F45%20PASS%20(MAE%201.54%E2%80%B2)-FFB636?style=flat-square)](docs/methodology.md)
[![Privacy](https://img.shields.io/badge/Privacy-Zero--Retention%20Offline-26E6CB?style=flat-square)](PRIVACY.md)

> **100% offline Windows astronomy, natal chart, 3D Solar System, and cultural calendar observatory with live NASA JPL Horizons DE440 verification, zero external telemetry, and strict CSP privacy.**

![Cosmoborn v4.1.0 Social Preview](assets/social-preview.png)

## Why Cosmoborn?
- **Research-Grade Ephemeris (8 Planets):** NASA JPL Standish Table 1 Keplerian elements (Mercury–Neptune, Earth as observer) with J2000→date precession, **Espenak & Meeus ΔT (`TT − UT1`)**, **IAU 1980 nutation (`Δψ`, `Δε`)**, and **GAST**.
- **Live NASA JPL Horizons DE440 Verification:** Built-in Ephemeris Lab runs **45 checkpoints** (5 historical epochs × 9 bodies, 1969–2024) right inside the app (`MAE = 1.54′`, `RMSE = 2.50′`, `Max = 9.36′`).
- **3 House Systems:** **Placidus**, **Equal House**, and **Whole Sign** with automatic polar-circle (`|φ| > 66°`) fallback and instant Natal Aspect Wheel redraw.
- **Cosmic Space Passport (`pasaport.html`):** Zero fortune-telling — live space odometer (Planck 2018 CMB `369.82 km/s`), 45 Hipparcos/Gaia star Light-Year Time Capsule, 10,000th-day countdown, and 7-planet ages.
- **66-Term Scientific Glossary (`sozluk.html`):** Searchable formulas, examples, A–Z jump bar, and cross-linked concepts.
- **5 Cultural Calendar Traditions:** Western Tropical, Lunar, Ancient Chinese, Old Turkic 12-Animal, and *İlm-i Ahkâm-ı Nücûm*.
- **1-Click Scientific Export:** Export **CSV** ephemeris tables and **JSON** scientific verification reports directly from the app.
- **30 Languages (incl. 3 RTL):** Lossless offline translation engine (`ar`, `fa`, `ur` RTL supported).

## Trust & Verification
- **Ephemeris & Conventions:** Documented in [`docs/methodology.md`](docs/methodology.md) and [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md).
- **Regression & Integrity:** Automated CI verifies zero leaked source/binary files in this showcase repository.
- **Privacy:** Zero accounts, zero tracking, zero birth data sent to any server; see [`SECURITY.md`](SECURITY.md) and [`PRIVACY.md`](PRIVACY.md).
- **Releases:** SHA-256 checksums published in [`checksums/SHA256SUMS.txt`](checksums/SHA256SUMS.txt) for every GitHub Release.

| Epoch (UTC) | ΔT | Sun | Moon | Mercury | Venus | Mars | Jupiter | Saturn | Uranus | Neptune |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| J2000.0 (`2000-01-01 12:00`) | +63.87 s | `0.84′` | `1.64′` | `1.10′` | `0.80′` | `0.80′` | `6.01′` | `9.36′` | `0.54′` | `0.11′` |
| 2024 Equinox (`2024-03-20 03:06`) | +73.99 s | `0.56′` | `1.90′` | `0.63′` | `0.65′` | `0.46′` | `2.74′` | `4.55′` | `1.23′` | `0.13′` |
| 2024 Eclipse (`2024-04-08 18:18`) | +74.04 s | `0.66′` | `0.56′` | `0.10′` | `0.71′` | `0.56′` | `2.45′` | `4.65′` | `1.31′` | `0.11′` |
| 2020 Conjunction (`2020-12-21 18:20`) | +72.13 s | `0.66′` | `1.01′` | `0.99′` | `0.76′` | `0.93′` | `0.31′` | `3.17′` | `2.00′` | `1.04′` |
| 1969 Apollo 11 (`1969-07-20 20:17`) | +39.74 s | `0.48′` | `1.26′` | `0.96′` | `0.45′` | `0.44′` | `0.80′` | `7.89′` | `0.78′` | `0.07′` |

## Screenshots
| Sky Map & 3D Solar System | 12-House Natal Aspect Wheel |
|---|---|
| ![Sky Map](assets/previews/preview_harita.png) | ![Natal Wheel](assets/previews/preview_story.png) |
| **Cosmic Passport (Zero Fortune-Telling)** | **66-Term Astronomy Glossary** |
| ![Cosmic Passport](assets/previews/preview_pasaport.png) | ![Glossary](assets/previews/preview_sozluk.png) |

## Download (Windows 10/11 x64 Portable Evaluation)
- **File:** `Cosmoborn.4.1.0-GitHub-Trial.exe` (`83,409,187` B / `79.55 MB`)
- **SHA-256:** `09F82C857A26C9E3EF902EB7207B0A09C99880AB61712FF591A963785C36A149`
- **Verify (PowerShell):**
  ```powershell
  Get-FileHash .\Cosmoborn.4.1.0-GitHub-Trial.exe -Algorithm SHA256
  ```
- **Website:** https://cosmoborn.cosmoborn-tr.workers.dev

> This repository hosts **documentation, verification benchmarks, checksums, and release binaries only** (proprietary source code is not distributed here).

Compare 3 birth charts against your preferred ephemeris tool and open an **Ephemeris Discrepancy** issue if you spot any difference!
