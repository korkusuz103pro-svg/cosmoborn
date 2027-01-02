# Methodology & Astronomical Conventions (`v4.1.0`)

## Core Parameters
- **Target Runtime:** Windows 10/11 (64-bit) Portable `.exe` (100% offline client-side execution with bundled `.woff2` fonts).
- **Reference Epoch & Precession:** J2000.0 (`JD 2451545.0`), transformed to mean equinox of date via general precession (`1.396971278°·T + 0.000308889°·T²`).
- **Time Scales & Historical DST:** Local wall-clock time → historical IANA timezone offset (`resolveHistoricalTzOffset()` via offline ICU `Intl.DateTimeFormat`, handling pre-2016 Turkey winter `UTC+2` / summer `UTC+3`, permanent `UTC+3` since Sept 2016, and global DST transitions) → UTC → `ΔT = TT − UT1` (Espenak & Meeus polynomial, 1600–2150) → Terrestrial Time `JD(TT)`.
- **Nutation & Sidereal Time:** Uses the **IAU 1980 / Jean Meeus Ch. 22** nutation series (`Δψ`, `Δε`) to compute true obliquity `ε = ε₀ + Δε` and Greenwich Apparent Sidereal Time (`GAST`). Compared with **IAU 2000B / IAU 2000A**, the difference in ecliptic longitude is on the order of `~0.001″–0.01″` (sub-milliarcsecond), which is **four to five orders of magnitude smaller** than our Keplerian ephemeris residuals (`~0.1′–9.4′`) and therefore negligible at observatory/educational scale.
- **Planetary Ephemeris:** All 8 Solar System planets (Mercury through Neptune, Earth as observer) via NASA JPL Standish Table 1 Keplerian elements (1800–2050 AD) with an 8-iteration Newton–Raphson Kepler solver, 3D heliocentric rotation (`helioXYZ`), Mallama–Hilton visual magnitude estimates, distance in AU & light-minutes, and retrograde detection (`Δλ/Δt < 0`).
- **Aberration, Light-Time & Parallax:**
  - NASA JPL Horizons DE440 reference values use geocentric center `500@399`, `ObsEcLon`, with light-time and stellar aberration (`LT+S`, annual aberration `~20.5″` ≈ `0.34′`).
  - Because Cosmoborn computes analytical geocentric apparent longitudes without a topocentric observer correction, **lunar topocentric parallax** (up to `~60′` / `1°` for an observer on Earth's surface relative to Earth's center) is explicitly NOT mixed into the geocentric DE440 residual comparison. Local horizon altitude/azimuth (`Alt`/`Az`) applies geocentric equatorial coordinates for star-chart projection.
- **Moon Phase Engine (ELP-2000 vs Mean Synodic Anchor):**
  - Lunar phase angle `Δλ = λ☾ − λ☉` and illuminated fraction `(1 − cos Δλ) / 2` are computed directly from the **ELP-2000 leading periodic longitude series** minus apparent solar longitude.
  - The mean synodic period (`29.530588853` days anchored to the `2000-01-06 18:14 UTC` New Moon) is retained **only as a secondary reference** for mean lunation cycle counting in the Cosmic Space Passport odometer (never replacing the true ELP-2000 phase calculation).
- **House Systems:** Supports **Placidus** (12-iteration semi-diurnal/semi-nocturnal arc solver), **Equal House**, and **Whole Sign**, with automatic safe fallback to Equal House above the polar circles (`|φ| > 66°`, see `examples/tromso-polar-fallback.json`).
- **Solar Twilight & 90-Day Events:** Sunrise/sunset (`90.833°`), civil (`96°`), nautical (`102°`), and astronomical twilight (`108°`); equinox/solstice bisection, eclipse node detection (`|β☾| < 1.55°`), supermoon proximity, and planetary oppositions.
- **Planck 2018 CMB Reference:** Main Cosmic Passport odometer uses the **Solar System CMB dipole velocity (`369.82 km/s` / `1,331,352 km/h`)**; the **Local Group CMB velocity (`~627 km/s` / `2,257,200 km/h`)** is displayed on a separate reference row so frames are never conflated.

## Reproducible NASA JPL Horizons DE440 Verification (45 Checkpoints)
Full machine-readable data and independent verifier live in [`docs/benchmarks/`](benchmarks/):
- [`docs/benchmarks/jpl-de440-45-checkpoints.json`](benchmarks/jpl-de440-45-checkpoints.json)
- [`docs/benchmarks/jpl-de440-45-checkpoints.csv`](benchmarks/jpl-de440-45-checkpoints.csv)
- [`docs/benchmarks/verify_metrics.py`](benchmarks/verify_metrics.py) (Python 3 stdlib, runs in CI)

Summary across 5 historical epochs × 9 bodies:
- **MAE:** `1.54′` (`0.0256°`)
- **RMSE:** `2.50′` (`0.0417°`)
- **Max Residual:** `9.36′` (`0.156°` — Saturn J2000 mutual perturbation)
- **Notable:** Neptune 1969 Apollo 11 `0.07′`, Mercury 2024 Eclipse `0.10′`, Sun 2024 Equinox `0.56′`, Moon 2024 Eclipse `0.56′`.

If you verify a chart against Swiss Ephemeris or NASA JPL Horizons and observe a discrepancy, please open an **Ephemeris Discrepancy** issue with exact UTC timestamp, latitude, longitude, and reference degrees.
