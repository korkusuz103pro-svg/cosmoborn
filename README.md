# Cosmoborn

**English** | [Türkçe](README.tr.md)

[![Release](https://img.shields.io/github/v/release/korkusuz103pro-svg/cosmoborn?label=release&color=D97757)](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest)
[![Platforms](https://img.shields.io/badge/platforms-Windows%20%7C%20macOS%20%7C%20Linux-2D313B)](#download-windows--macos--linux)
[![Languages](https://img.shields.io/badge/languages-30%20(incl.%20RTL)-E2B98B)](#features)
[![CI](https://img.shields.io/github/actions/workflow/status/korkusuz103pro-svg/cosmoborn/ci.yml?branch=main&label=CI)](https://github.com/korkusuz103pro-svg/cosmoborn/actions)
[![License](https://img.shields.io/badge/license-Evaluation%20%2F%20Proprietary-7A9480)](LICENSE)

> **Explore the exact sky of the moment you were born — 100% offline, privacy-first, across 3 operating systems and 30 languages.**

![Cosmoborn Observatory Sky Map](assets/previews/preview_harita.png)

---

## Why Cosmoborn?

Most sky and chart apps require an account, send birth data to third-party servers, or only show a single Western zodiac wheel. **Cosmoborn** runs locally on your desktop as an offline astronomical observatory and comparative cultural-calendar atlas.

- **Zero External Account & Zero Retention:** Your birth date, time, and city stay on your device. No analytics, tracking cookies, or telemetry.
- **5 Historical & Astronomical Traditions:** Tropical Sun sign, Lunar phase & Moon sign (ELP-2000), Ancient Chinese zodiac (Wu Xing), Ancient Turkic 12-Animal calendar (Nevruz epoch), and Classical *İlm-i Ahkâm-ı Nücûm* (28 lunar mansions).
- **Real Astronomical Core:** Julian Day (JD), Greenwich/Local Sidereal Time (GMST/LST), Ascendant (ASC), Midheaven (MC), 12 Houses, planetary aspects, retrograde detection, and daily transits.
- **31 High-FPS GPU Cosmic Transitions:** Custom zero-`shadowBlur` canvas transitions (wormhole, black hole, LIGO gravity waves, 4D hypercube, Dyson sphere, Antikythera gear portal, aurora, phoenix nova, and more).
- **Interactive Discover Hub:** Cursor-rub **Torch Ignition Ritual** for daily streaks, Mood Resonance Crystal, 1900–2050 Time Machine starfield warp, 30-question offline Astronomy & Calendar Quiz Arena, and 30 collectible holographic badges.
- **30 Languages (RTL Included):** Automatic browser/system detection with full right-to-left layout support for Arabic (`ar`), Persian (`fa`), and Urdu (`ur`).
- **Lite Mode for Older / Small Screens:** Flexible `720×540+` window, automatic and manual `⚡ Lite Mode` (32 stars, 30 FPS cap, blur disabled).

---

## Download (Windows · macOS · Linux)

The **GitHub Evaluation Build (`v3.5.0`)** gives **1 full birth-chart trial** per device (including the sky map, 5 traditions, Torch Ritual, Mood Crystal, Quiz Arena, and badges). Full multi-profile, Time Machine, and 2-person synastry features are available in the full edition via the [official website](https://cosmoborn.cosmoborn-tr.workers.dev/) or `supportcosmoborn@gmail.com`.

| Platform | Package | Min. Requirements |
| --- | --- | --- |
| **Windows (x64)** | [`Cosmoborn 3.5.0-GitHub-Trial.exe`](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest) | Windows 10/11 (64-bit) · 2-core CPU · 4 GB RAM (`2 GB` Lite Mode) · 350 MB disk |
| **macOS Apple Silicon** | [`Cosmoborn-3.5.0-GitHub-Trial-mac-arm64.zip`](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest) | macOS 12+ (M1–M4) · 4 GB Unified Memory · 400 MB disk |
| **macOS Intel (x64)** | [`Cosmoborn-3.5.0-GitHub-Trial-mac-x64.zip`](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest) | macOS 12+ (x64) · Core i5+ · 4 GB RAM · 420 MB disk |
| **Linux (x64)** | [`Cosmoborn-3.5.0-GitHub-Trial-linux-x64.tar.gz`](https://github.com/korkusuz103pro-svg/cosmoborn/releases/latest) | Ubuntu 20.04+ / Debian 11+ / Fedora 36+ · 4 GB RAM · 380 MB disk |

### Quick Start (30 Seconds)

**Verify SHA-256 checksums** before running any binary (see [`checksums/SHA256SUMS.txt`](checksums/SHA256SUMS.txt)):

```powershell
# Windows (PowerShell)
Get-FileHash "Cosmoborn 3.5.0-GitHub-Trial.exe" -Algorithm SHA256
```

```bash
# macOS
shasum -a 256 Cosmoborn-3.5.0-GitHub-Trial-mac-arm64.zip

# Linux
sha256sum Cosmoborn-3.5.0-GitHub-Trial-linux-x64.tar.gz
tar -xzf Cosmoborn-3.5.0-GitHub-Trial-linux-x64.tar.gz
cd Cosmoborn-3.5.0-GitHub-Trial-linux-x64 && ./cosmoborn.sh
```

> **First-run OS note:** Unsigned community builds may trigger Windows SmartScreen (*More info → Run anyway*) or macOS Gatekeeper (*Right-click → Open*). Always verify the SHA-256 hash matches the release notes first.

---

## Screenshots

| 5 Burç & Takvim Sistemi | İki Kişilik Uyum (Tam Sürüm) | 9:16 Story Kartı |
| :---: | :---: | :---: |
| ![5 Zodiac Systems](assets/previews/preview_burclar.png) | ![Two-Person Synastry](assets/previews/preview_uyum.png) | ![Story Export](assets/previews/preview_story.png) |

---

## Trust & Verification

- **Ephemeris & Conventions:** Documented in [`docs/methodology.md`](docs/methodology.md) and [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md) (Tropical zodiac, Whole-Sign/Placidus-style house boundaries, J2000 reference, UTC offset handling, and high-latitude safety fallbacks).
- **Regression & Integrity CI:** Every push and PR runs real validation checks in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) verifying documentation links, JSON fixtures, checksum manifest format, and zero leaked secrets.
- **Privacy:** No birth data is stored on any server, logged, or sold; see [`SECURITY.md`](SECURITY.md) and [`PRIVACY.md`](PRIVACY.md).
- **Releases:** SHA-256 checksums are published on every GitHub Release (`checksums/SHA256SUMS.txt`).
- **Help Verify:** Compare 3 charts against your favorite ephemeris tool (e.g. Swiss Ephemeris or JPL Horizons) and open an [**Ephemeris Discrepancy** issue](.github/ISSUE_TEMPLATE/ephemeris_discrepancy.yml) if you spot a difference!

---

## Roadmap

- [x] Offline astronomical core (JD, GMST/LST, ASC, MC, 12 houses, aspects, retrograde, transits)
- [x] 5 historical & cultural zodiac/calendar traditions
- [x] Interactive Discover Hub (Torch Ignition Ritual, Mood Crystal, Time Machine, 30-question Quiz, 30 badges)
- [x] 31 high-FPS GPU cosmic page transitions & zero-overflow responsive UI
- [x] 30 languages with full RTL support (`ar`, `fa`, `ur`)
- [x] Windows, macOS (arm64/x64), and Linux (x64) packages with SHA-256 checksums
- [ ] Expanded golden fixture dataset for polar latitudes & historical DST boundaries
- [ ] Community-contributed translations refinement
- [ ] Optional Homebrew cask / Linux AppImage & Flatpak packaging

---

## Contributing, Security & Legal Notice

- **Educational & Cultural Scope:** Cosmoborn is a student astronomy and cultural-history project (Istikbal Science & Technology Club). It does **not** provide fortune-telling, prophecy, medical, psychological, or legal advice (compliant with Turkish Law No. 677 & KVKK No. 6698).
- **AI Transparency:** Portions of UI copy, documentation, and build tooling were developed with AI-assisted engineering workflows and manually reviewed/verified with automated test suites.
- **Contributing:** See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
- **Contact & Full Edition Requests:** [`supportcosmoborn@gmail.com`](mailto:supportcosmoborn@gmail.com)
- **License:** See [`LICENSE`](LICENSE).
