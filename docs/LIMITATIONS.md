# Known Limitations

1. **Platform Scope (`v4.1.0`):** Cosmoborn is published exclusively as a **Windows 10/11 (64-bit) portable `.exe`**. macOS and Linux builds are no longer distributed.
2. **Historical DST Transitions:** Users enter their UTC offset manually via the timezone selector; automatic historical IANA DST databases for pre-1970 city births are not bundled offline.
3. **Polar Latitudes (`|lat| > 66°`):** Placidus house cusps and horizon twilight calculations switch to safe numerical fallbacks (`Equal House`, `polar-day` / `polar-night` states) to prevent mathematical singularities.
4. **Evaluation Build Scope:** The GitHub Trial Edition limits usage to **1 birth chart per device** with 3D Orrery time-lapse, Time Machine, multi-profile management, and 2-person synastry locked to the full edition.
5. **Outer Planet Perturbation Floor:** Standish Table 1 Keplerian elements yield `MAE = 1.54′` against NASA JPL Horizons DE440; Saturn reaches up to `9.36′` due to the long-period Jupiter–Saturn mutual perturbation.
6. **Unsigned Community Binary:** Release binaries are not yet code-signed with a commercial EV certificate. Always verify SHA-256 checksums before running.
7. **Educational Scope:** Cultural traditions (Chinese, Turkic 12-Animal, *İlm-i Ahkâm-ı Nücûm*) are presented for historical and educational exploration only.
