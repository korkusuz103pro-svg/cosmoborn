# Known Limitations

1. **Platform Scope (`v4.0.0`):** Cosmoborn is published exclusively as a **Windows 10/11 (64-bit) portable `.exe`**. macOS and Linux builds are no longer distributed.
2. **Historical DST Transitions:** Users enter their UTC offset manually via the timezone selector; automatic historical IANA DST databases for pre-1970 city births are not bundled offline.
3. **Polar Latitudes (`|lat| > 66°`):** High-latitude horizon calculations switch to safe numerical fallbacks to prevent undefined Ascendant singularities.
4. **Evaluation Build Scope:** The GitHub Trial Edition limits usage to **1 birth chart per device** with 3D Orrery time-lapse, Time Machine, multi-profile management, and 2-person synastry locked to the full edition.
5. **Unsigned Community Binary:** Release binaries are not yet code-signed with a commercial EV certificate. Always verify SHA-256 checksums before running.
6. **Educational Scope:** Cultural traditions (Chinese, Turkic 12-Animal, *İlm-i Ahkâm-ı Nücûm*) are presented for historical and educational exploration only.
