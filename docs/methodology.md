# Methodology & Astronomical Conventions (`v4.1.1`)

## Core Parameters
- **Target Runtime:** Windows 10/11 (64-bit) Portable `.exe` (100% offline execution with 14 bundled `.woff2` fonts).
- **Reference Epoch & Precession:** J2000.0 (`JD 2451545.0`), transformed to true equinox of date using IAU 2006 mean obliquity (`ε₀`) and general precession.
- **Time Scales & Historical DST:** Local wall-clock time → historical IANA timezone offset (`resolveHistoricalTzOffset()` via offline ICU `Intl.DateTimeFormat`, handling pre-2016 Turkey winter `UTC+2` / summer `UTC+3`, permanent `UTC+3` since Sept 2016, and global DST transitions) → UTC → `ΔT = TT − UT1` (Espenak & Meeus 2006 polynomial, 1600–2150) → Terrestrial Time `JD(TT)`.
- **Planetary Ephemeris (VSOP87D):** Heliocentric ecliptic longitude, latitude, and radius vector *(L, B, R)* for Mercury–Neptune (including Earth as observer) are computed from the **VSOP87D** analytical theory (Bretagnon & Francou, 1988) using **1,997 periodic terms** truncated at `≥ 1 × 10⁻⁶`. This replaces the lower-accuracy Standish Table 1 Keplerian model from `v4.1.0`, reducing Saturn's J2000 residual from **`9.36′` to `0.01′`** (`850×` improvement).
- **Lunar Ephemeris (ELP-2000/82):** Geocentric ecliptic longitude, latitude, and distance of the Moon are computed from the **60-term ELP-2000/82** truncated series (Meeus Ch. 47, Table 47.A; Chapront-Touzé & Chapront, 1983/1988) with `A₁`/`A₂`/`L′−F` additive planetary/Venus/Earth-figure arguments and lunar light-time correction (`~1.28 s`).
- **Nutation & Sidereal Time (IAU 2000B):** Upgraded from IAU 1980 to **IAU 2000B** (McCarthy & Luzum, 2003; **77 lunisolar terms** via BSD-3 ERFA `nut00b.c`), yielding nutation in longitude `Δψ` and obliquity `Δε` within **`~0.001″`** (1 milliarcsecond) of the full 1,365-term IAU 2000A series — three orders of magnitude tighter than our `1.03″` (`0.02′`) planetary/lunar residual floor. True obliquity `ε = ε₀ + Δε` feeds Greenwich Apparent Sidereal Time (`GAST`).
- **Light-Time, Annual Aberration & FK5 Conversion:**
  - **Planets:** 3-iteration light-time retardation (`τ = Δ / c`, `c = 173.144632674 AU/day`), Earth-velocity **annual stellar aberration**, and **FK5 frame offset (`−0.09033″`)**.
  - **Sun:** Solar aberration (`−20.49552″ / R`) + FK5 + IAU 2000B nutation.
  - **Geocentric vs. Topocentric Parallax:** NASA JPL Horizons DE440 reference values use geocentric center `500@399`, `ObsEcLon`, with light-time and aberration (`LT+S`). Because **lunar topocentric parallax** can reach up to **`~60′` (`1°`)** for a surface observer relative to Earth's center, topocentric parallax is explicitly **NOT mixed** into the geocentric DE440 benchmark comparison. Local horizon Alt/Az star-dial projections apply observer latitude/longitude cleanly on the separate sky-projection stage.
- **Moon Phase Engine (ELP-2000/82 vs. Mean Synodic Anchor):**
  - Lunar phase angle `Δλ = λ☾ − λ☉` and illuminated fraction `(1 − cos Δλ) / 2` are computed directly from the **60-term ELP-2000/82 apparent longitude** minus apparent solar longitude.
  - The mean synodic period (`29.530588853` days anchored to `2000-01-06 18:14 UTC`) is retained **strictly as a secondary odometer reference** for average lunation cycle counting in the Cosmic Space Passport — never replacing the true ELP-2000/82 phase calculation.
- **House Systems:** Supports **Placidus** (12-iteration semi-diurnal/semi-nocturnal arc solver), **Equal House**, and **Whole Sign**, with automatic safe fallback to Equal House above the polar circles (`|φ| > 66°`, see `examples/reykjavik_polar.json` & `examples/tromso-polar-fallback.json`).
- **Planck 2018 CMB Reference:** Main Cosmic Space Passport odometer uses the **Solar System CMB dipole velocity (`369.82 km/s` / `1,331,352 km/h`)**; the **Local Group CMB velocity (`~627 km/s` / `2,257,200 km/h`)** is displayed on a separate reference row so inertial frames are never conflated.

## Reproducible NASA JPL Horizons DE440 Verification (108 Checkpoints)
Full machine-readable data (12 epochs 1930–2035 × 9 bodies, incl. polar `|φ|>66°`, southern hemisphere, and pre-2016 Turkey summer/winter DST) and standalone Python 3 verifier live in [`docs/benchmarks/`](benchmarks/):
- [`docs/benchmarks/jpl-de440-checkpoints.json`](benchmarks/jpl-de440-checkpoints.json)
- [`docs/benchmarks/jpl-de440-checkpoints.csv`](benchmarks/jpl-de440-checkpoints.csv)
- [`docs/benchmarks/verify_metrics.py`](benchmarks/verify_metrics.py) (zero external dependencies, runs in CI)
- Live zero-install browser verifier: [https://cosmoborn.cosmoborn-tr.workers.dev/lab](https://cosmoborn.cosmoborn-tr.workers.dev/lab)

Measured summary (`CENTER='500@399'`, `QUANTITIES='31'` `ObsEcLon`, `LT+S`):
- **MAE:** `0.02′` (`0.0172′` ≈ `1.03″`) — target `< 0.5′`
- **RMSE:** `0.03′` (`0.0281′`)
- **Max Residual:** `0.15′` (`0.1546′`, Moon 2035 Eclipse) — target `< 1.5′`
- **Comparison vs. `v4.1.0`:** Saturn J2000 dropped `9.36′ → 0.01′` (**850× improvement**); overall MAE dropped `1.54′ → 0.02′` (**90× improvement**).

If you verify a chart against Swiss Ephemeris or NASA JPL Horizons and observe a discrepancy, please open an **Ephemeris Discrepancy** issue with exact UTC timestamp, latitude, longitude, and reference degrees.
