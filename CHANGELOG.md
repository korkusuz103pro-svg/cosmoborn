# Changelog

All notable changes to Cosmoborn releases are documented in this file.

## [4.1.0] — 2026-12-29 (TÜBİTAK Final Edition · 8 Planets, NASA JPL DE440 Verification, ΔT/Nutation & Placidus)
### Added
- **Research-Grade Ephemeris Engine:** Added **Uranus & Neptune** (all 8 Solar System planets, NASA JPL Standish Table 1 + J2000→date precession), **Espenak & Meeus ΔT (`TT − UT1`)**, **IAU 1980 Nutation (`Δψ`, `Δε`)**, true obliquity `ε`, and **`GAST`**.
- **Live NASA JPL Horizons DE440 Verification Lab (`analiz.html`):** Evaluates 5 historical epochs × 9 bodies (**45/45 checkpoints**) live in-app with **`MAE = 1.54′`**, **`RMSE = 2.50′`**, **`Max = 9.36′`** (Neptune 1969: `0.07′`, Mercury 2024 eclipse: `0.10′`).
- **3 House Systems:** **Placidus**, **Equal House**, and **Whole Sign** switcher with instant Natal Wheel & 12-House redraw and safe polar-circle fallback (`|φ| > 66°`).
- **Astronomical Twilight & 90-Day Events:** Sunrise/sunset, civil/nautical/astronomical twilight, equinox/solstice bisection, eclipse node detection (`|β☾| < 1.55°`), supermoon proximity, and planetary oppositions across all 7 geocentric planets.
- **Expanded Glossary & Starlight Data:** Glossary expanded **54 → 66 terms**; Cosmic Passport updated with **45 Hipparcos/Gaia stars** (incl. Canopus), **Neptune**, and **Planck 2018 CMB velocity (`369.82 km/s`)**.
- **Scientific Export:** 1-click **CSV** ephemeris and **JSON** scientific report export via allowlisted IPC (`cosmoborn:save-text`).

### Fixed & Hardened
- Fixed J2000 fallback date bug in **3D Orrery** & **Natal Aspect Wheel** (`computeResultData()` now exposes top-level `jd`, `jdTT`, `deltaTSec`, `nutation`, `gastDeg`, `houseSystem`, `twilight`).
- Restyled **Natal Aspect Wheel** & **Share Card** to Spectral Midnight Sapphire (`#0F285C` → `#040A1A`).
- Removed **all remaining inline styles**: **18/18 HTML pages** pass strict CSP (`0` inline scripts, `0` inline styles, `0` inline handlers).
- Fixed `i18n.js` `[data-i18n]` / `[data-nav-id]` cache skip during `tr → en → ar → tr` language switches.

## [4.0.0] — 2026-12-28 (Spectral Observatory · Glossary, Integrated Passport & Refreshed Previews)
### Added
- **Interactive Astronomy & Astrology Glossary (`sozluk.html`):** 54 searchable terms across Astrophysics, Natal Chart & Aspects, Ancient Calendars & Culture, and Observation & Constellations with formulas, examples, A–Z jump bar, and clickable related terms.
- **Fully Integrated Cosmic Space Passport (`pasaport.html`):** Native `#appTopNav` integration, 3-column guide strip, scientific *"How Is It Calculated?"* notes, latitude-aware Earth axial spin velocity, 6-planet progress bars, full 30-language translation, and vibrant Spectral Observatory `1080×1920` PNG export.
- **Vibrant Spectral Observatory Theme (App + Website):** Midnight Sapphire (`#070B16` / `#101A32`), Solar Gold (`#FFB636`), Aurora Teal (`#26E6CB`), Nebula Coral (`#FF5D7A`), and Stellar Cobalt (`#4F8CFF`) with subtle balanced outer margins and refreshed preview screenshots.
- **Direct GitHub Download Flow:** Official website download links point directly to `github.com/korkusuz103pro-svg/cosmoborn`.

## [4.0.0] — 2026-12-27 (Apex Edition · Windows-Only 1-Trial Release)
### Added
- **Interactive 3D Celestial Orrery:** Real-time 3D perspective Solar System synced to the birth Julian Day with drag-to-orbit, zoom, Saturn rings, Earth–Moon orbit, and clickable planet telemetry HUD. *(Time-lapse playback reserved for the Full Edition.)*
- **Precision Natal Aspect Geometry Wheel:** Circular 12-house zodiac wheel on `analiz.html` with ASC/MC axes, anti-overlap planet markers, retrograde `℞` badges, color-coded aspect chords, hover inspector, and `1200×1200` PNG export.
- **Cosmic Space Passport (`pasaport.html`):** Built for astronomy lovers & skeptics alike — zero fortune-telling, 100% verifiable physics & time metrics: live ticking space odometer, 45-star Light-Year Time Capsule, 10,000th-day countdown, UN population curve, 6-planet ages & birthdays, and `1080×1920` PNG export.
- **Pure 144 FPS 5-Act Procedural Intro:** Replaced external Blender video with an instant crisp procedural sequence highlighting **all 20 bright constellations** and the active **12-zodiac seal** at full foreground contrast (Sun softly behind) with opaque curtain exit.
- **Full-Bleed Edge-to-Edge Layout:** Zero side margins across both the Windows app and showcase website.
- **Full-DOM 30-Language Translation Engine:** Lossless `WeakMap` + `TreeWalker` + `MutationObserver` engine translating all 16 desktop pages and the full website (including RTL).
- **Local Sky Journal:** Personal reflections stamped automatically with real Moon phase and illumination %, stored 100% locally with Markdown/JSON export.

### Changed / Removed
- **Removed Sound Engine & `⌘K` Command Palette:** Silent-by-design observatory experience with a cleaner top navigation bar.
- **Harmonized Boot & Shutdown Palette:** Aligned boot and shutdown animations to the Warm Obsidian (`#0D0E11/#121316`) + Brass (`#D8A474`) + Ivory (`#F2EDE4`) palette.
- **Windows x64 Portable Only:** Retired macOS (`arm64`/`x64`) and Linux (`x64`) builds to focus exclusively on the hardened Windows 10/11 (64-bit) portable `.exe` evaluation release.
- **Zero Source Code Guarantee:** CI explicitly verifies zero source files exist in this repository.

## [3.5.0] — 2026-12-25 (Initial GitHub Release — Superseded)
- Interactive Discover Hub (Torch Ignition Ritual, Mood Crystal, Quiz Arena, 30 badges), 31 GPU transitions, 30 languages (incl. RTL), and zero-overflow UI.
