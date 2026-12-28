# Cosmoborn

**English** | [Türkçe](README.tr.md)

[![Release](https://img.shields.io/github/v/release/korkusuz103pro-svg/cosmoborn?label=release&color=FFB636)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![Platform](https://img.shields.io/badge/platform-Windows%20x64%20Portable-101A32)](#download-windows-x64-portable)
[![Languages](https://img.shields.io/badge/languages-30%20(incl.%20RTL)-26E6CB)](#why-cosmoborn)
[![CI](https://img.shields.io/github/actions/workflow/status/korkusuz103pro-svg/cosmoborn/ci.yml?branch=main&label=CI)](https://github.com/korkusuz103pro-svg/cosmoborn/actions)
[![License](https://img.shields.io/badge/license-Evaluation%20%2F%20No%20Source-4F8CFF)](LICENSE)

> **Cosmoborn v4.0.0 Spectral Observatory — Explore the exact sky of the moment you were born in an interactive 3D Solar System, precision natal aspect wheel, Cosmic Space Passport (zero horoscopes), 54-term Astronomy Glossary, and 30 languages. Windows x64 Portable, 100% offline.**

![Cosmoborn Observatory Sky Map](assets/previews/preview_harita.png)

---

## What's New in v4.0.0 Spectral Observatory

- **Interactive Astronomy & Astrology Glossary (`sozluk.html`):** 54 searchable, category-filterable terms across Astrophysics & Celestial Mechanics, Natal Chart & Aspects, Ancient Calendars & Culture, and Observation & Constellations — complete with formulas, real examples, A–Z jump bar, and clickable related terms.
- **Fully Integrated Cosmic Space Passport (`pasaport.html`):** Native top navigation, profile sync, scientific *"How Is It Calculated?"* explainers for all 4 sections, latitude-aware Earth axial spin velocity, planetary birthday progress bars, full 30-language translation, and one-click `1080×1920` PNG export.
- **Vibrant Spectral Observatory Redesign (App + Website):** Midnight Sapphire surfaces (`#070B16` / `#101A32`) paired with Solar Gold (`#FFB636`), Aurora Teal (`#26E6CB`), Nebula Coral (`#FF5D7A`), and Stellar Cobalt (`#4F8CFF`) — high contrast, crisp hairline depth, and balanced outer margins.
- **Direct GitHub Download Flow:** The official website links directly to this repository's verified Windows x64 release.

## Why Cosmoborn?

Most sky and chart apps require an account, send birth data to third-party servers, or only show a single Western zodiac wheel. **Cosmoborn** runs locally on Windows as an offline astronomical observatory and comparative cultural-calendar atlas. **Source code is intentionally not distributed in this repository** — only documentation, verification checksums, previews, and the checksummed evaluation binary release are hosted here.

- **Interactive 3D Celestial Orrery (`harita.html`):** Real J2000 planetary longitudes rendered in 3D perspective with drag-to-orbit, zoom, glowing Sun, Saturn's rings, Earth–Moon system, and clickable planet telemetry HUD.
- **Precision 12-House Natal Aspect Wheel (`analiz.html`):** Circular zodiac wheel anchored at `ASC`/`MC` with anti-overlap planetary placement, retrograde `℞` markers, color-coded aspect chords, hover inspector, and `1200×1200` PNG export.
- **Cosmic Space Passport (`pasaport.html` — Zero Horoscopes, 100% Astrophysics):** Live ticking space odometer, Starlight Time Machine (45 Hipparcos/Gaia stars), 10,000th-day countdown, UN birth-year population curve, exact ages on 6 planets, and `1080×1920` PNG export.
- **5 Historical & Astronomical Traditions:** Tropical Sun sign, Lunar phase & Moon sign (ELP-2000), Ancient Chinese zodiac (Wu Xing), Ancient Turkic 12-Animal calendar (Nevruz epoch), and Classical *İlm-i Ahkâm-ı Nücûm* (28 lunar mansions).
- **30 Languages (RTL Included) & Lite Mode:** Full right-to-left layout support for Arabic (`ar`), Persian (`fa`), and Urdu (`ur`), plus flexible `720×540+` Lite Mode for older PCs.

---

## Download (Windows x64 Portable)

The **GitHub Evaluation Build (`v4.0.0`)** is distributed **exclusively as a Windows x64 portable `.exe`** and grants **1 full birth-chart trial per device** (hardware-bound seal).

| Platform | Package | Min. Requirements |
| --- | --- | --- |
| **Windows (x64 Portable)** | [`Cosmoborn.4.0.0-GitHub-Trial.exe`](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest) | Windows 10/11 (64-bit) · 2-core CPU · 4 GB RAM (`2 GB` Lite Mode) · 350 MB disk |

> Full multi-profile, 3D Orrery time-lapse, 1900–2050 Time Machine, and 2-person synastry features are available in the Full Edition via the [official website](https://cosmoborn.cosmoborn-tr.workers.dev/) or `supportcosmoborn@gmail.com`.

### Quick Start (30 Seconds)

**Verify the SHA-256 checksum** before running (see [`checksums/SHA256SUMS.txt`](checksums/SHA256SUMS.txt)):

```powershell
# Windows (PowerShell)
Get-FileHash "Cosmoborn.4.0.0-GitHub-Trial.exe" -Algorithm SHA256
```

> **First-run Windows note:** Unsigned community builds may trigger Windows SmartScreen (*More info → Run anyway*). Always verify the SHA-256 hash matches the release notes first.

---

## Screenshots

| Cosmic Space Passport (`pasaport.html`) | Astronomy & Astrology Glossary (`sozluk.html`) |
| :---: | :---: |
| ![Cosmic Space Passport](assets/previews/preview_pasaport.png) | ![Astronomy Glossary](assets/previews/preview_sozluk.png) |

| 5 Zodiac & Calendar Systems | Two-Person Synastry (Full Edition) | 12-House Aspect Wheel |
| :---: | :---: | :---: |
| ![5 Zodiac Systems](assets/previews/preview_burclar.png) | ![Two-Person Synastry](assets/previews/preview_uyum.png) | ![Aspect Wheel](assets/previews/preview_story.png) |

---

## Trust & Verification

- **No Source Code Distribution:** Source files are excluded and enforced via CI; the packaged binary uses AST string obfuscation, AES-256-GCM vault sealing, and hardened Electron fuses.
- **Ephemeris & Conventions:** Documented in [`docs/methodology.md`](docs/methodology.md) and [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md).
- **Regression & Integrity CI:** Every push and PR runs checks in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) verifying required governance files, JSON fixtures, single Windows `.exe` checksum format, zero leaked secrets, and zero leaked source files.
- **Privacy:** No birth data is stored on any server, logged, or sold; see [`SECURITY.md`](SECURITY.md) and [`PRIVACY.md`](PRIVACY.md).
- **Releases:** SHA-256 checksums are published on every GitHub Release (`checksums/SHA256SUMS.txt`).

---

## Contributing, Security & Legal Notice

- **Educational & Cultural Scope:** Cosmoborn is a student astronomy and cultural-history project (Istikbal Science & Technology Club). It does **not** provide fortune-telling, prophecy, medical, psychological, or legal advice (compliant with Turkish Law No. 677 & KVKK No. 6698).
- **AI Transparency:** Portions of UI copy, documentation, and build tooling were developed with AI-assisted engineering workflows and manually reviewed/verified with automated test suites.
- **Contact & Full Edition Requests:** [`supportcosmoborn@gmail.com`](mailto:supportcosmoborn@gmail.com)
- **License:** See [`LICENSE`](LICENSE).
