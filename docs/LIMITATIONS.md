# Known Limitations

1. **Historical DST Transitions:** Users enter their UTC offset manually via the timezone selector; automatic historical IANA DST databases for pre-1970 city births are not bundled offline.
2. **Polar Latitudes (`|lat| > 66°`):** High-latitude horizon calculations switch to safe numerical fallbacks to prevent undefined Ascendant singularities.
3. **Evaluation Build Scope:** The GitHub Trial Edition limits usage to **1 birth chart per device** with Time Machine, multi-profile management, and 2-person synastry locked to the full edition.
4. **Unsigned Community Binaries:** Release binaries are not yet code-signed with commercial EV/Apple Developer certificates. Verify SHA-256 checksums before running.
5. **Educational Scope:** Cultural traditions (Chinese, Turkic 12-Animal, *İlm-i Ahkâm-ı Nücûm*) are presented for historical and educational exploration only.
