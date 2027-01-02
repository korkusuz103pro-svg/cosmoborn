# Cosmoborn `v4.1.0` — TÜBİTAK Final Edition

**English** | [Türkçe](README.tr.md)

[![Release](https://img.shields.io/badge/release-v4.1.0-768CAA?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![Platform](https://img.shields.io/badge/Windows-10%2F11%20x64%20Portable-546A87?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![JPL DE440](https://img.shields.io/badge/NASA%20JPL%20DE440-45%2F45%20PASS%20(MAE%201.54%E2%80%B2)-9FB3CE?style=flat-square)](docs/benchmarks/jpl-de440-45-checkpoints.json)
[![Privacy](https://img.shields.io/badge/Privacy-Zero--Retention%20Offline-768CAA?style=flat-square)](PRIVACY.md)

> **100% offline Windows astronomy, 3D Solar System, natal chart, and cultural calendar observatory with reproducible NASA JPL Horizons DE440 verification, bundled `.woff2` fonts, historical IANA/DST, and zero telemetry.**

![Cosmoborn v4.1.0 Social Preview](assets/social-preview.png)

## Why Cosmoborn?
- **Research-Grade Ephemeris (8 Planets):** NASA JPL Standish Table 1 Keplerian elements (Mercury–Neptune, Earth as observer), J2000→date precession, **Espenak & Meeus ΔT (`TT − UT1`)**, **IAU 1980 nutation (`Δψ`, `Δε`)**, and **GAST**.
- **Reproducible NASA JPL DE440 Verification:** Built-in Ephemeris Lab + public proof pack ([`JSON`](docs/benchmarks/jpl-de440-45-checkpoints.json), [`CSV`](docs/benchmarks/jpl-de440-45-checkpoints.csv), [`verify_metrics.py`](docs/benchmarks/verify_metrics.py)) covering **45 checkpoints** (`MAE = 1.54′`, `RMSE = 2.50′`, `Max = 9.36′`).
- **Historical IANA / DST Support:** Accurate pre-2016 Turkey winter/summer DST (`UTC+2`/`UTC+3`) and global IANA zones via offline ICU `Intl.DateTimeFormat`.
- **3 House Systems:** **Placidus**, **Equal House**, and **Whole Sign** with automatic Arctic/Antarctic (`|φ| > 66°`) Equal House fallback.
- **Cosmic Space Passport (`pasaport.html`):** Zero fortune-telling — live space odometer (Planck 2018 CMB `369.82 km/s`; Local Group `~627 km/s` shown separately), 45 Hipparcos/Gaia star Light-Year Time Capsule, 10,000th-day countdown, and **7-planet ages**.
- **Scientific Mode Toggle:** Instant one-click switch separating Astrophysics/Observatory tools from Cultural & Historical traditions (`18` total HTML screens: `1` Home + `17` sequential deck views).
- **66-Term Glossary & 5 Calendar Traditions:** Searchable offline definitions alongside Western Tropical, Lunar, Ancient Chinese, Old Turkic, and *İlm-i Ahkâm-ı Nücûm* traditions.
- **30 Languages (incl. 3 RTL):** Full offline localization (`ar`, `fa`, `ur` RTL supported).

## Trust & Verification
- **Ephemeris & Conventions:** [`docs/methodology.md`](docs/methodology.md) and [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md).
- **Reproducible Benchmarks:** [`docs/benchmarks/jpl-de440-45-checkpoints.json`](docs/benchmarks/jpl-de440-45-checkpoints.json) · [`verify_metrics.py`](docs/benchmarks/verify_metrics.py).
- **Golden Fixtures:** [`examples/istanbul-j2000-placidus.json`](examples/istanbul-j2000-placidus.json) · [`examples/tromso-polar-fallback.json`](examples/tromso-polar-fallback.json) · [`examples/sydney-southern-dst.json`](examples/sydney-southern-dst.json).
- **Privacy & Integrity:** Zero accounts, zero telemetry, zero birth data sent externally; see [`SECURITY.md`](SECURITY.md) and [`PRIVACY.md`](PRIVACY.md).
- **Releases:** SHA-256 checksums published in [`checksums/SHA256SUMS.txt`](checksums/SHA256SUMS.txt) and checked identically in CI.

| Epoch | ΔT | Sun | Moon | Mer | Ven | Mar | Jup | Sat | Ura | Nep |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| J2000.0 | +63.87 s | `0.84′` | `1.64′` | `1.10′` | `0.80′` | `0.80′` | `6.01′` | `9.36′` | `0.54′` | `0.11′` |
| 2024 Equinox | +73.99 s | `0.56′` | `1.90′` | `0.63′` | `0.65′` | `0.46′` | `2.74′` | `4.55′` | `1.23′` | `0.13′` |
| 2024 Eclipse | +74.04 s | `0.66′` | `0.56′` | `0.10′` | `0.71′` | `0.56′` | `2.45′` | `4.65′` | `1.31′` | `0.11′` |
| 2020 Conj. | +72.13 s | `0.66′` | `1.01′` | `0.99′` | `0.76′` | `0.93′` | `0.31′` | `3.17′` | `2.00′` | `1.04′` |
| 1969 Apollo 11 | +39.74 s | `0.48′` | `1.26′` | `0.96′` | `0.45′` | `0.44′` | `0.80′` | `7.89′` | `0.78′` | `0.07′` |

## Screenshots (Anonymous `J2000.0` Reference Epoch)
| 60-Constellation Sky Map | 3D Solar System (Orrery) |
|---|---|
| ![Sky Map](assets/previews/preview_harita.png) | ![3D Orrery](assets/previews/preview_orrery.png) |
| **12-House Natal Aspect Wheel** | **Cosmic Space Passport (7 Planets)** |
| ![Aspect Wheel](assets/previews/preview_story.png) | ![Cosmic Passport](assets/previews/preview_pasaport.png) |
| **66-Term Astronomy Glossary** | **Two-Person Synastry** |
| ![Glossary](assets/previews/preview_sozluk.png) | ![Synastry](assets/previews/preview_uyum.png) |

## Download (Windows 10/11 x64 Portable Evaluation)
- **Evaluation Scope:** **3 distinct birth charts** per device + **unlimited access** to all 5 NASA JPL DE440 scientific reference epochs.
- **File:** `Cosmoborn.4.1.0-GitHub-Trial.exe` (`83,389,592` B / `79.53 MB`)
- **SHA-256:** `542274027E853EE7A793935D68F9985480732DE2F8BEEF497E38EC05868AC483`
- **Verify (PowerShell):**
  ```powershell
  Get-FileHash .\Cosmoborn.4.1.0-GitHub-Trial.exe -Algorithm SHA256
  ```
- **Download Page:** https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest
- **Official Showcase:** https://cosmoborn.cosmoborn-tr.workers.dev

> This repository hosts **documentation, reproducible benchmark data, golden fixtures, checksums, and release binaries only** (proprietary source code is not distributed here).

Compare 3 birth charts against your preferred ephemeris tool and open an **Ephemeris Discrepancy** issue if you spot any difference!
