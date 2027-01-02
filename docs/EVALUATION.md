# User Evaluation & Competitive Comparison (`v4.1.1`)

> **Integrity Notice:** Real usability testing with participants has **not yet been conducted**. No fabricated scores appear in this document. All participant cells are intentionally marked `[VERİ GİRİLECEK]` pending field testing.

## 1. Usability Study Protocol (`N ≥ 15–30` Participants)

- **Design:** Anonymized task-based usability evaluation (no names, birth dates, or personal identifiers recorded).
- **Devices:** Windows 10/11 (64-bit) desktop/laptop running portable `Cosmoborn v4.1.1` in offline mode + browser check on `/lab`.
- **Standard Tasks:**
  - **T1:** Launch app offline, enter anonymous reference epoch (`2000-01-01 12:00 · Istanbul`), and open Sky Map.
  - **T2:** Switch house system (`Equal` → `Placidus`) and verify Ascendant / MC readout.
  - **T3:** Open Ephemeris Lab, run NASA JPL DE440 check, and export CSV/JSON.
  - **T4:** Toggle **Salt Bilimsel Mod (TÜBİTAK / Gözlemevi)** and confirm cultural tabs hide cleanly.
  - **T5:** Verify `/lab` live demo in browser and download residual report.
- **Metrics:**
  - **SUS Score (Brooke, 1996):** `0–100` (sum of odd items `(x - 1)` + even items `(5 - x)`, multiplied by `2.5`).
  - **Task Completion Rate (%)** & **Mean Task Time (s)**
  - **Error Count per Participant**

### Anonymized Participant Data Sheet (Template)

| Participant ID | Cohort / Grade | T1 (s) | T2 (s) | T3 (s) | T4 (s) | T5 (s) | Errors | Raw SUS (0–100) | Notes |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| P01 | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` |
| P02 | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` |
| P03 | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` |
| ... | *(add P04–P30)* | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` | `[VERİ GİRİLECEK]` |

### Aggregate Summary

| Metric | Value | Benchmark Target |
| --- | :---: | :---: |
| Sample Size (`N`) | `[VERİ GİRİLECEK]` | `15–30` |
| Mean SUS Score | `[VERİ GİRİLECEK]` | `≥ 70` (good), `≥ 80` (excellent) |
| Mean Task Completion Rate | `[VERİ GİRİLECEK]` | `≥ 90%` |
| Mean Task Duration (s) | `[VERİ GİRİLECEK]` | `< 60 s` per task |
| Total Navigation/UI Errors | `[VERİ GİRİLECEK]` | `< 0.5` per participant |

---

## 2. Objective Feature Comparison

| Criterion | Cosmoborn `v4.1.1` | Stellarium (Desktop) | SkySafari | Astro.com (Web) |
| --- | --- | --- | --- | --- |
| **Core Ephemeris Accuracy** | VSOP87D + ELP-2000/82 + IAU 2000B (`MAE 0.02′` vs 108 JPL DE440 checkpoints) | Full VSOP87 / DE430–440 (sub-arcsecond observatory grade) | High-precision commercial catalog ephemeris | Swiss Ephemeris (sub-arcsecond) |
| **100% Offline Execution** | Yes (bundled `.woff2`, local JS, opt-in DSS2) | Yes | Yes (core sky offline) | No (server-side web app) |
| **Built-In JPL Verification Lab** | Yes (desktop Ephemeris Lab + browser `/lab`, CSV/JSON export) | No interactive DE440 residual benchmark tab | No | No |
| **Zero-Install Browser Verification** | Yes (`/lab`, zero external CDNs) | Limited web preview | No | Web-only |
| **Portable Single-File Windows Build** | Yes (`~80 MB` portable `.exe`, no installer) | Installer required | Mobile-first (paid tiers) | N/A |
| **30 Languages incl. 3 RTL (`ar`/`fa`/`ur`)** | Yes (desktop + showcase) | Extensive multilingual | Limited languages | Selected European languages |
| **Cultural Calendar Archive** | 5 traditions (Tropical, Lunar, Chinese, Old Turkic, *Ahkâm-ı Nücûm*) | Sky cultures (visual star lore) | Minimal cultural history | Western/Vedic charts only |
| **Scientific Mode Separation** | Yes (one-click **Salt Bilimsel Mod** toggle) | Astronomy-only by design | Astronomy-only | Astrology-focused |
| **Zero Telemetry / Zero Accounts** | Yes (no accounts, no analytics, zero birth data leaves PC) | Yes | Optional accounts/store | Account/cookie/ad model |
| **Price** | Free (evaluation: 3 charts + unlimited JPL Lab) | Free & open source (GPL) | Paid / freemium tiers | Freemium / paid |
