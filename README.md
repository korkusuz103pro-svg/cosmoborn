# Cosmoborn

**English** | [Türkçe](README.tr.md)

[![Release](https://img.shields.io/github/v/release/korkusuz103pro-svg/cosmoborn?label=release&color=D97757)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![Platform](https://img.shields.io/badge/platform-Windows%20x64%20Portable-2D313B)](#download-windows-x64-portable)
[![Languages](https://img.shields.io/badge/languages-30%20(incl.%20RTL)-E2B98B)](#why-cosmoborn)
[![CI](https://img.shields.io/github/actions/workflow/status/korkusuz103pro-svg/cosmoborn/ci.yml?branch=main&label=CI)](https://github.com/korkusuz103pro-svg/cosmoborn/actions)
[![License](https://img.shields.io/badge/license-Evaluation%20%2F%20No%20Source-7A9480)](LICENSE)

> **Cosmoborn v4.0.0 Apex Edition — Explore the exact sky of the moment you were born in an interactive 3D Solar System, precision natal aspect wheel, and 30 languages. Windows x64 Portable, 100% offline.**

![Cosmoborn Observatory Sky Map](assets/previews/preview_harita.png)

---

## Why Cosmoborn?

Most sky and chart apps require an account, send birth data to third-party servers, or only show a single Western zodiac wheel. **Cosmoborn** runs locally on Windows as an offline astronomical observatory and comparative cultural-calendar atlas. **Source code is intentionally not distributed in this repository** — only documentation, verification checksums, previews, and the signed/checksummed evaluation binary release are hosted here.

- **Interactive 3D Celestial Orrery (`harita.html`):** Real J2000 planetary longitudes rendered in 3D perspective with drag-to-orbit, zoom, glowing Sun, Saturn's rings, Earth–Moon system, and clickable planet telemetry HUD. *(Time-lapse playback is unlocked in the full edition.)*
- **Precision 12-House Natal Aspect Wheel (`analiz.html`):** Circular zodiac wheel anchored at `ASC`/`MC` with anti-overlap planetary placement, retrograde `℞` markers, color-coded aspect chords, hover inspector, and `1200×1200` PNG export.
- **Cosmic Space Passport (`pasaport.html` — Zero Horoscopes, 100% Astrophysics):** Live ticking space odometer (billion km traveled since birth), Starlight Time Machine (45 real Hipparcos/Gaia stars matching your birth year), 10,000th-day countdown, UN birth-year population curve, exact ages on 6 planets, and one-click `1080×1920` PNG export.
- **Pure 144 FPS 5-Act Cinema Intro (`intro-animation.js`):** Instant procedural dome aperture chronometer, 650-star warp tunnel, J2000 Solar System lock, **all 20 bright constellations brought to the razor-sharp foreground** (Sun receding softly behind), and a full-brightness 12-zodiac seal with opaque curtain exit.
- **Full-Bleed Silent Observatory UI:** Edge-to-edge frameless layout with zero side margins, distraction-free silent operation (no audio engine), and harmonized Obsidian + Brass boot/shutdown animations.
- **Local Sky Journal (`kesfet.html#journal`):** 100% local personal reflections automatically stamped with that day's computed Moon phase & illumination %, exportable as Markdown or JSON.
- **5 Historical & Astronomical Traditions:** Tropical Sun sign, Lunar phase & Moon sign (ELP-2000), Ancient Chinese zodiac (Wu Xing), Ancient Turkic 12-Animal calendar (Nevruz epoch), and Classical *İlm-i Ahkâm-ı Nücûm* (28 lunar mansions).
- **Interactive Discover Hub & 31 High-FPS Transitions:** Cursor-rub **Torch Ignition Ritual**, Mood Resonance Crystal, 30-question offline Astronomy & Calendar Quiz Arena, 30 holographic badges, and 31 zero-`shadowBlur` canvas transitions.
- **30 Languages (RTL Included) & ⚡ Lite Mode:** Full right-to-left layout support for Arabic (`ar`), Persian (`fa`), and Urdu (`ur`), plus flexible `720×540+` Lite Mode for older PCs.

---

## Download (Windows x64 Portable)

The **GitHub Evaluation Build (`v4.0.0`)** is distributed **exclusively as a Windows x64 portable `.exe`** and grants **1 full birth-chart trial per device** (hardware-bound seal). macOS and Linux builds have been retired in `v4.0.0` to focus exclusively on Windows quality and security.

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

| 5 Burç & Takvim Sistemi | İki Kişilik Uyum (Tam Sürüm) | 9:16 Story Kartı |
| :---: | :---: | :---: |
| ![5 Zodiac Systems](assets/previews/preview_burclar.png) | ![Two-Person Synastry](assets/previews/preview_uyum.png) | ![Story Export](assets/previews/preview_story.png) |

---

## Trust & Verification

- **No Source Code Distribution:** Source files are excluded and enforced via CI; the packaged binary uses AST string obfuscation, AES-256-GCM vault sealing, and hardened Electron fuses.
- **Ephemeris & Conventions:** Documented in [`docs/methodology.md`](docs/methodology.md) and [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md).
- **Regression & Integrity CI:** Every push and PR runs checks in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) verifying required governance files, JSON fixtures, single Windows `.exe` checksum format, zero leaked secrets, and zero leaked source files.
- **Privacy:** No birth data is stored on any server, logged, or sold; see [`SECURITY.md`](SECURITY.md) and [`PRIVACY.md`](PRIVACY.md).
- **Releases:** SHA-256 checksums are published on every GitHub Release (`checksums/SHA256SUMS.txt`).

---

## Roadmap

- [x] Offline astronomical core (JD, GMST/LST, ASC, MC, 12 houses, aspects, retrograde, transits)
- [x] Interactive 3D Celestial Orrery & Precision Natal Aspect Wheel (`v4.0.0`)
- [x] Full-bleed silent UI, 6-Act Cinema map intro & Obsidian+Brass boot/shutdown (`v4.0.0`)
- [x] Full-DOM lossless 30-language translation engine with RTL support (`v4.0.0`)
- [x] Interactive Discover Hub (Torch Ignition Ritual, Mood Crystal, 30-question Quiz, 30 badges)
- [x] 31 high-FPS GPU cosmic page transitions & 30 languages with full RTL support
- [x] Windows x64 Portable single-trial release with SHA-256 checksum
- [ ] Expanded golden fixture dataset for polar latitudes & historical DST boundaries

---

## Contributing, Security & Legal Notice

- **Educational & Cultural Scope:** Cosmoborn is a student astronomy and cultural-history project (Istikbal Science & Technology Club). It does **not** provide fortune-telling, prophecy, medical, psychological, or legal advice (compliant with Turkish Law No. 677 & KVKK No. 6698).
- **AI Transparency:** Portions of UI copy, documentation, and build tooling were developed with AI-assisted engineering workflows and manually reviewed/verified with automated test suites.
- **Contact & Full Edition Requests:** [`supportcosmoborn@gmail.com`](mailto:supportcosmoborn@gmail.com)
- **License:** See [`LICENSE`](LICENSE).
