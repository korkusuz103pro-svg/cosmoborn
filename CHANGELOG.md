# Changelog

All notable changes to Cosmoborn releases are documented in this file.

## [4.1.1] — 2027-01-02 (TÜBİTAK Final Edition — Sub-Arcminute VSOP87D, Live `/lab` & 0-TL Trust)
### Scientific Accuracy & Ephemeris Upgrade
- **VSOP87D + IAU 2000B + 60-Term ELP-2000/82:** Upgraded planetary ephemeris from Standish Table 1 to **1,997-term VSOP87D** (`≥ 1e-6`), nutation from IAU 1980 to **77-term IAU 2000B** (McCarthy & Luzum, 2003), lunar theory to **60-term ELP-2000/82**, plus 3-iteration light-time, Earth-velocity annual aberration (`20.49552″`), and FK5 (`−0.09033″`).
- **108/108 NASA JPL Horizons DE440 Checkpoints (`MAE = 0.02′`):** Expanded public verification pack from 45 to **108 checkpoints** (12 epochs 1930–2035 incl. polar, southern hemisphere, and pre-2016 Turkey DST): **`MAE = 0.02′` (`1.03″`)**, **`RMSE = 0.03′`**, **`Max = 0.15′`** (Saturn improved **`9.36′ → 0.01′`**).
- **Zero-Install Live Jury Demo (`/lab`):** Deployed `https://cosmoborn.cosmoborn-tr.workers.dev/lab` with zero external CDNs, live browser-computed `MAE`/`RMSE`/`Max`, interactive residual chart, CSV/JSON download, and 4 anonymous sky-dial presets.
- **Offline Proof & Usability Evaluation:** Published real `Get-NetTCPConnection` proof (`EXTERNAL_CONNECTIONS=0` in `docs/offline-proof.md`) and honest competitor + SUS evaluation protocol (`docs/EVALUATION.md`, `[VERİ GİRİLECEK]` placeholders).

### 0-TL Trust, Automation & Quality Gates
- **Automated Release Pipeline (`release.yml`):** Computes exact SHA-256 & byte size, signs binaries with **GitHub Artifact Attestation (`actions/attest-build-provenance@v2`)**, updates `SHA256SUMS.txt`, `README*.md`, `docs/release-manifest.json`, and Release notes with VirusTotal URL & calm SmartScreen guidance.
- **CI Hardening & Playwright E2E (`e2e-lighthouse.yml`):** CI verifies SHA-256 sync against live `/version.json`, strict release-policy compliance, and 108-checkpoint `verify_metrics.py`; Playwright tests `1440×900`, `1280×720`, `390×844` × `tr`/`en`/`ar` RTL.
- **Google Lighthouse 95–100:** Live `/` (`98 / 97 / 100 / 100`) and `/lab` (`100 / 100 / 100 / 100`), documented in `docs/benchmarks/lighthouse-summary.md`.
- **Evaluation Exemption:** All **12** NASA JPL DE440 scientific epochs are now unlimited inside the 3-chart Evaluation Edition.

## [4.1.0] — 2027-01-02 (TÜBİTAK Final Edition · Production Hardening & Benchmark Pack)
### Added
- **Reproducible NASA JPL DE440 Proof Pack:** Published initial `45/45` checkpoints (`MAE = 1.54′`, `RMSE = 2.50′`, `Max = 9.36′`), golden fixtures, 14 bundled `.woff2` fonts, `resolveHistoricalTzOffset()`, **Salt Bilimsel Mod** toggle, unified docked bottom bar (`18` HTML pages: `1` Home + `17` sequential), and 2D star-map collision avoidance.

### Security & Visual System
- Apple Pro Dark (`#000000` / `#1D1D1F` / `#F5F5F7`) with Nordic Slate-Steel accents (`#546A87` / `#637895` / `#768CAA` / `#9FB3CE`), `>= 4.5:1` WCAG AA contrast, Lucide SVG icons, Planck 2018 CMB vs Local Group separation, **7-planet ages**, Cloudflare Turnstile, KV `jti` replay protection, and real Rate Limiting bindings.

## [4.0.1] — 2026-12-28 (Glossary, Integrated Passport & Refreshed Previews)
- Interactive astronomy/astrology glossary (`sozluk.html`) and integrated Cosmic Space Passport (`pasaport.html`).

## [4.0.0] — 2026-12-27 (Apex Edition · Windows-Only Portable Release)
- Interactive 3D Celestial Orrery, 12-House Natal Aspect Wheel, 144 FPS procedural intro, 30-language engine, Windows x64 portable only.

## [3.5.0] — 2026-12-25 (Initial GitHub Release — Superseded)
- Interactive Discover Hub, 31 GPU transitions, and initial 30-language support.
