# Changelog

All notable changes to Cosmoborn releases are documented in this file.

## [4.1.0] — 2027-01-02 (TÜBİTAK Final Edition · Production Hardening & Benchmark Pack)
### Added
- **Reproducible NASA JPL DE440 Proof Pack:** Published `docs/benchmarks/jpl-de440-45-checkpoints.json`, `.csv`, and standalone Python verifier `docs/benchmarks/verify_metrics.py` (`45/45` checkpoints, `MAE = 1.54′`, `RMSE = 2.50′`, `Max = 9.36′`), plus 4 numerical golden fixtures in `examples/` (İstanbul J2000.0, Tromsø polar fallback, Sydney southern summer DST).
- **100% Offline Typography & Historical IANA/DST:** Bundled 14 local `.woff2` font files (`Plus Jakarta Sans`, `JetBrains Mono`) removing all external font CDN calls; added `resolveHistoricalTzOffset()` supporting pre-2016 Turkey winter/summer DST (`UTC+2`/`UTC+3`) and global IANA zones.
- **Salt Bilimsel Mod & Grouped Navigation:** Separated Astrophysics/Observatory tools from Cultural/Historical traditions in the top bar with a one-click scientific mode toggle for jury presentations.
- **Unified Docked Observatory Bar:** Replaced floating corner buttons and side arrows with one zero-overlap docked bottom bar (`#obsBottomBar`) across all **18 HTML pages** (`1` Home Hub + `17` sequential deck pages `01 / 17`–`17 / 17`).
- **2D Star-Map Collision Avoidance:** Bounding-box label placement with zenith/compass/star exclusions and crisp single-line legend with degree badges.
- **3-Chart Evaluation + Unlimited JPL DE440 Lab:** Updated GitHub evaluation quota from 1 to **3 distinct birth charts** per device, while exempting all 5 built-in NASA JPL DE440 reference epochs.

### Security & Visual System
- **Active Palette:** Apple Pro Dark (`#000000` / `#1D1D1F` / `#F5F5F7`) with Nordic Slate-Steel accents (`#546A87` / `#637895` / `#768CAA` / `#9FB3CE`), `>= 4.5:1` WCAG AA contrast, Lucide SVG icons, and slate dotted glossary highlights.
- **Cosmic Passport:** Standardized dual `km/sn` + `km/sa` velocity units, separated Solar System CMB dipole (`369.82 km/s`) from Local Group (`~627 km/s`), and updated planetary ages to **7 planets** (Mercury–Neptune).
- **Desktop & Edge Hardening:** Removed all inline `onerror=` handlers, tightened CSP (`font-src 'self' data:`), added Cloudflare Turnstile + KV `jti` replay protection + real Rate Limiting bindings on the showcase Worker.

## [4.0.1] — 2026-12-28 (Glossary, Integrated Passport & Refreshed Previews)
### Added
- **Interactive Astronomy & Astrology Glossary (`sozluk.html`):** Searchable terms across Astrophysics, Natal Chart & Aspects, Ancient Calendars & Culture, and Observation & Constellations.
- **Integrated Cosmic Space Passport (`pasaport.html`):** Native top navigation integration, latitude-aware Earth axial spin velocity, planetary orbital progress bars, 30-language translation, and `1080×1920` PNG export.

## [4.0.0] — 2026-12-27 (Apex Edition · Windows-Only Portable Release)
### Added
- **Interactive 3D Celestial Orrery & 12-House Natal Aspect Wheel:** Real-time 3D perspective Solar System and circular ASC/MC-anchored aspect chord wheel with `1200×1200` PNG export.
- **144 FPS Procedural 5-Act Intro & 30-Language Engine:** Zero external video files; lossless `WeakMap` + `TreeWalker` + `MutationObserver` localization including `ar`, `fa`, `ur` RTL.
- **Windows x64 Portable Only:** Retired macOS and Linux builds to focus exclusively on the hardened Windows 10/11 (64-bit) portable `.exe`.

## [3.5.0] — 2026-12-25 (Initial GitHub Release — Superseded)
- Interactive Discover Hub, 31 GPU transitions, and initial 30-language support.
