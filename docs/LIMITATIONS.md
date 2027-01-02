# Known Limitations (`v4.1.1`)

1. **Platform Scope:** Cosmoborn is published exclusively as a **Windows 10/11 (64-bit) portable `.exe`**. macOS and Linux builds are not distributed.
2. **Pre-1970 Local DST Reforms:** Offline ICU `Intl.DateTimeFormat` accurately resolves modern and pre-2016 Turkey DST (`UTC+2`/`UTC+3`) plus global IANA time zones. For pre-1970 births with undocumented local municipal clock reforms, users can override the UTC offset manually via the timezone selector.
3. **Polar Latitudes (`|lat| > 66°`):** Placidus house cusps and solar twilight switch to safe numerical fallbacks (`Equal House`, `polar-day` / `polar-night` states) to prevent mathematical singularities.
4. **Evaluation Build Scope:** The GitHub Evaluation Edition limits custom chart creation to **3 distinct birth charts per device**, while granting **unlimited access** to all **12 NASA JPL DE440 scientific reference epochs**.
5. **Ephemeris Truncation Window:** VSOP87D (1,997 terms) + 60-term ELP-2000/82 + IAU 2000B achieve `MAE = 0.02′` (`1.03″`) and `Max = 0.15′` across 1930–2035. Sub-arcsecond astrometry for telescope guiding or multi-millennium ancient eclipse reconstruction requires full multi-thousand-term DE440 Chebyshev kernels.
6. **Code Signing Status (0 TL Budget):** Commercial EV/OV code-signing certificates are not currently used, so Windows SmartScreen may display an "Unknown publisher" prompt on first launch. Verify SHA-256 (`checksums/SHA256SUMS.txt`), VirusTotal SHA-256 report, and GitHub Artifact Attestation (`gh attestation verify`) before running.
7. **User Study Pending:** Formal usability testing (`N ≥ 15–30`, SUS) has not yet been executed; `docs/EVALUATION.md` deliberately leaves participant cells as `[VERİ GİRİLECEK]` until field tests are completed.
8. **Educational Scope:** Cultural traditions (Chinese, Turkic 12-Animal, *İlm-i Ahkâm-ı Nücûm*) are presented strictly for historical and educational exploration, never fortune-telling or medical/legal advice.
