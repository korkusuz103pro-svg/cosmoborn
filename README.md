# Cosmoborn `v4.1.1` — TÜBİTAK Final Edition

**English** | [Türkçe](README.tr.md)

[![CI Integrity](https://github.com/korkusuz103pro-svg/cosmoborn/actions/workflows/ci.yml/badge.svg)](https://github.com/korkusuz103pro-svg/cosmoborn/actions/workflows/ci.yml)
[![Playwright E2E](https://github.com/korkusuz103pro-svg/cosmoborn/actions/workflows/e2e-lighthouse.yml/badge.svg)](https://github.com/korkusuz103pro-svg/cosmoborn/actions/workflows/e2e-lighthouse.yml)
[![Release](https://img.shields.io/badge/release-v4.1.1-768CAA?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![Platform](https://img.shields.io/badge/Windows-10%2F11%20x64%20Portable-546A87?style=flat-square)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![JPL DE440](https://img.shields.io/badge/NASA%20JPL%20DE440-108%2F108%20PASS%20(MAE%200.02%E2%80%B2)-9FB3CE?style=flat-square)](docs/benchmarks/jpl-de440-checkpoints.json)
[![Privacy](https://img.shields.io/badge/Privacy-Zero--Retention%20Offline-768CAA?style=flat-square)](PRIVACY.md)

> **Zero-Install Live Verification Demo (for Reviewers & Jury):** **[https://cosmoborn.cosmoborn-tr.workers.dev/lab](https://cosmoborn.cosmoborn-tr.workers.dev/lab)** — verify all **108 NASA JPL Horizons DE440 checkpoints** (live browser-computed `MAE`, `RMSE`, `Max`), interactive residual chart, CSV/JSON export, and 4 anonymous sky-dial presets with zero installation and zero external CDNs.

> **100% offline Windows astronomy, 3D Solar System, natal chart, and cultural calendar observatory powered by VSOP87D + ELP-2000/82 + IAU 2000B (`MAE 0.02′` vs NASA JPL DE440), bundled `.woff2` fonts, historical IANA/DST, and zero telemetry.**

![Cosmoborn v4.1.1 Social Preview](assets/social-preview.png)

## 60-Second Silent Walkthrough
![Cosmoborn 60s Walkthrough](assets/demo-walkthrough.gif)

## Science vs. Cultural History Separation
Cosmoborn includes a one-click **Pure Scientific Mode (`Salt Bilimsel Mod — TÜBİTAK / Gözlemevi`)** toggle in the top bar that cleanly hides cultural/historical modules when presenting pure astrophysics and celestial mechanics:

| Layer | Modules | Basis |
|---|---|---|
| **Astrophysics & Celestial Mechanics** *(Scientific Mode)* | 60-Constellation Sky Dial, 3D Solar System Orrery, Ephemeris Lab (`/lab`), Cosmic Space Passport (Planck 2018 CMB `369.82 km/s` dipole; Local Group `~627 km/s` separately), Twilight & 90-Day Events, 66-Term Glossary | VSOP87D, ELP-2000/82, IAU 2000B, NASA JPL DE440, Hipparcos/Gaia |
| **Cultural & Historical Traditions** *(Educational Archive)* | Western Tropical, Lunar Cycle, Ancient Chinese (*Wu Xing*), Old Turkic 12-Animal Calendar, *İlm-i Ahkâm-ı Nücûm* & *Zîc* tables, 100+100 historical figures | Historical astronomy & comparative cultural education (zero fortune-telling) |

## Why Cosmoborn `v4.1.1`?
- **Sub-Arcminute Ephemeris (8 Planets + Sun + Moon):** Full **VSOP87D** heliocentric series (**1,997 terms** at `≥ 1e-6`), **60-term ELP-2000/82** lunar theory, **IAU 2000B** nutation (**77 lunisolar terms** + IAU 2006 obliquity), **Espenak–Meeus `ΔT`**, **3-iteration light-time**, **Earth-velocity annual aberration (`20.49552″`)**, and **FK5 (`−0.09033″`)**.
- **108/108 NASA JPL Horizons DE440 Verified:** Across 12 epochs (1930–2035, incl. polar `|φ|>66°`, southern hemisphere, pre-2016 Turkey summer/winter DST) × 9 bodies: **`MAE = 0.02′` (`1.03″`)**, **`RMSE = 0.03′`**, **`Max = 0.15′`** (Saturn improved `9.36′ → 0.01′`, **850×**!).
- **Zero-Install Jury Lab (`/lab`):** Live browser calculation of `MAE`/`RMSE`/`Max` with interactive residual chart and CSV/JSON export; Lighthouse report tracked in [`docs/benchmarks/lighthouse-summary.md`](docs/benchmarks/lighthouse-summary.md).
- **100% Offline Proof (`0` External Packets):** Verified via Windows `Get-NetTCPConnection` (`EXTERNAL_CONNECTIONS=0`, 100% `127.0.0.1` loopback); full reproduction steps in [`docs/offline-proof.md`](docs/offline-proof.md).
- **3 House Systems & Historical IANA/DST:** Placidus, Equal House, and Whole Sign (`|φ| > 66°` automatic Equal House fallback), offline ICU historical DST (`UTC+2`/`UTC+3` pre-2016 Turkey and global zones), **18 HTML screens** (`1` Home + `17` sequential deck views), and **30 languages (incl. `ar`, `fa`, `ur` RTL)**.

## Trust & Verification (0 TL Budget)
- **Ephemeris & Conventions:** [`docs/methodology.md`](docs/methodology.md) and [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md).
- **Open Verification Pack (108 Checkpoints):** [`jpl-de440-checkpoints.json`](docs/benchmarks/jpl-de440-checkpoints.json) · [`jpl-de440-checkpoints.csv`](docs/benchmarks/jpl-de440-checkpoints.csv) · [`verify_metrics.py`](docs/benchmarks/verify_metrics.py) (stdlib Python 3, runs in CI).
- **Golden Fixtures:** [`istanbul_j2000.json`](examples/istanbul_j2000.json) · [`reykjavik_polar.json`](examples/reykjavik_polar.json) · [`sydney_southern.json`](examples/sydney_southern.json) · [`tromso-polar-fallback.json`](examples/tromso-polar-fallback.json).
- **Offline Proof & Usability Evaluation:** [`docs/offline-proof.md`](docs/offline-proof.md) · [`docs/EVALUATION.md`](docs/EVALUATION.md) *(participant SUS cells intentionally `[VERİ GİRİLECEK]` — zero fabricated data)* · [`lighthouse-summary.md`](docs/benchmarks/lighthouse-summary.md).
- **Privacy & Releases:** Zero accounts, zero telemetry, zero birth data leaves PC. See [`SECURITY.md`](SECURITY.md) and [`PRIVACY.md`](PRIVACY.md). Checksums in [`checksums/SHA256SUMS.txt`](checksums/SHA256SUMS.txt) are checked in CI against `README.md`, `README.tr.md`, and live `/version.json`.

### NASA JPL Horizons DE440 Residuals (Headline 5 of 12 Epochs — Full 108 Points in `docs/benchmarks/`)
| Epoch | UTC | Sun | Moon | Mer | Ven | Mar | Jup | Sat | Ura | Nep |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| J2000.0 | `2000-01-01 12:00` | `0.01′` | `0.01′` | `0.01′` | `0.01′` | `0.01′` | `0.01′` | `0.01′` | `0.01′` | `0.02′` |
| 2024 Equinox | `2024-03-20 03:06` | `0.01′` | `0.07′` | `0.01′` | `0.01′` | `0.01′` | `0.01′` | `0.01′` | `0.04′` | `0.04′` |
| 2024 Eclipse | `2024-04-08 18:18` | `0.01′` | `0.00′` | `0.01′` | `0.01′` | `0.01′` | `0.00′` | `0.01′` | `0.03′` | `0.03′` |
| 2020 Conj. | `2020-12-21 18:20` | `0.01′` | `0.08′` | `0.00′` | `0.00′` | `0.01′` | `0.01′` | `0.01′` | `0.03′` | `0.03′` |
| 1969 Apollo 11 | `1969-07-20 20:17` | `0.00′` | `0.02′` | `0.00′` | `0.00′` | `0.01′` | `0.00′` | `0.00′` | `0.01′` | `0.01′` |

*All 12 epochs (108 checkpoints, 1930–2035): `MAE = 0.02′`, `RMSE = 0.03′`, `Max = 0.15′` (Moon 2035 Eclipse).*

## Screenshots (Anonymous `J2000.0` Reference Epoch)
| 60-Constellation Sky Map | 3D Solar System (Orrery) |
|---|---|
| ![Sky Map](assets/previews/preview_harita.png) | ![3D Orrery](assets/previews/preview_orrery.png) |
| **12-House Natal Aspect Wheel** | **Zero-Install Live `/lab` JPL Verification** |
| ![Aspect Wheel](assets/previews/preview_story.png) | ![Live Lab](assets/previews/preview_lab.png) |
| **Cosmic Space Passport (7 Planets)** | **66-Term Astronomy Glossary** |
| ![Cosmic Passport](assets/previews/preview_pasaport.png) | ![Glossary](assets/previews/preview_sozluk.png) |

## Download (Windows 10/11 x64 Portable Evaluation)
- **Evaluation Scope:** **3 distinct birth charts** per device + **unlimited access** to all **12 NASA JPL DE440 scientific reference epochs**.
- **File:** `Cosmoborn.4.1.1-GitHub-Trial.exe` (`83,435,265` B / `79.57 MB`)
- **SHA-256:** `84512EFD84DA2435FBE0C732DA9DDBEE8895BE3418577835158F0846E238D513`
- **VirusTotal Analysis:** [Verify SHA-256 on VirusTotal](https://www.virustotal.com/gui/file/84512EFD84DA2435FBE0C732DA9DDBEE8895BE3418577835158F0846E238D513)
- **PowerShell Integrity Check:**
  ```powershell
  Get-FileHash .\Cosmoborn.4.1.1-GitHub-Trial.exe -Algorithm SHA256
  ```
- **GitHub Artifact Attestation (SLSA Build Provenance):**
  ```bash
  gh attestation verify Cosmoborn.4.1.1-GitHub-Trial.exe --repo korkusuz103pro-svg/cosmoborn
  ```
- **SmartScreen Notice:** *Because a commercial code-signing certificate is not yet used, Windows SmartScreen may display an "Unknown publisher" prompt. You can verify the SHA-256 hash, VirusTotal report, and GitHub Artifact Attestation before running.*
- **Download Page:** https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest
- **Official Showcase & Live Lab:** https://cosmoborn.cosmoborn-tr.workers.dev · https://cosmoborn.cosmoborn-tr.workers.dev/lab

> This repository hosts **documentation, reproducible benchmark data, golden fixtures, automated quality gates, checksums, and release binaries only** (proprietary desktop source code is not distributed here).

Verify 3 charts against your preferred ephemeris tool — or open [`/lab`](https://cosmoborn.cosmoborn-tr.workers.dev/lab) right now in your browser — and file an **Ephemeris Discrepancy** issue if you spot any difference!
