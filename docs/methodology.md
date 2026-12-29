# Methodology & Astronomical Conventions (`v4.1.0`)

## Core Parameters
- **Target Runtime:** Windows 10/11 (64-bit) Portable `.exe` (100% offline client-side execution).
- **Reference Epoch:** J2000.0 (`JD 2451545.0`), transformed to mean equinox of date via general precession (`1.396971278°·T + 0.000308889°·T²`).
- **Time Scales:** UTC → `ΔT = TT − UT1` (Espenak & Meeus polynomial, 1600–2150) → Terrestrial Time `JD(TT)`.
- **Nutation & Sidereal Time:** IAU 1980 / Jean Meeus Ch. 22 nutation in longitude (`Δψ`) & obliquity (`Δε`), true obliquity `ε = ε₀ + Δε`, Greenwich Apparent Sidereal Time (`GAST`), and Local Sidereal Time (`LST`).
- **Planetary Ephemeris:** All 8 Solar System planets (Mercury through Neptune, Earth as observer) via NASA JPL Standish Table 1 Keplerian elements (1800–2050 AD) with 8-iteration Newton–Raphson solver, 3D heliocentric rotation (`helioXYZ`), Mallama–Hilton visual magnitude estimates, distance in AU & light-minutes, and retrograde detection (`Δλ/Δt < 0`).
- **House Systems:** Supports **Placidus** (12-iteration semi-diurnal/semi-nocturnal arc solver), **Equal House**, and **Whole Sign**, with automatic safe fallback to Equal House above the polar circles (`|φ| > 66°`).
- **Solar Twilight & Events:** Sunrise/sunset (`90.833°`), civil (`96°`), nautical (`102°`), and astronomical twilight (`108°`); equinox/solstice bisection, eclipse node detection (`|β☾| < 1.55°`), supermoon proximity, and planetary oppositions.
- **Moon Phase Engine:** Synodic lunar cycle anchored to `2000-01-06 18:14 UTC` (`29.530588853` days) with ELP-2000 leading periodic terms and illumination `(1 − cos Δλ) / 2`.
- **Planck 2018 CMB Reference:** Solar System dipole velocity `369.82 km/s` (Local Group ≈ `627 km/s`).

## NASA JPL Horizons DE440 Verification (45 Checkpoints)
5 independent historical epochs (`J2000.0`, `2024 Vernal Equinox`, `2024 Total Solar Eclipse`, `2020 Great Conjunction`, `1969 Apollo 11`) × 9 bodies (Sun, Moon, Mercury–Neptune):
- **MAE:** `1.54′` (`0.0256°`)
- **RMSE:** `2.50′` (`0.0417°`)
- **Max Residual:** `9.36′` (`0.156°` — Saturn J2000 mutual perturbation)
- **Notable:** Neptune 1969 Apollo 11 `0.07′`, Mercury 2024 Eclipse `0.10′`, Sun 2024 Equinox `0.56′`, Moon 2024 Eclipse `0.56′`.

If you verify a chart against Swiss Ephemeris or NASA JPL Horizons and observe a discrepancy, please open an **Ephemeris Discrepancy** issue with exact UTC timestamp, latitude, longitude, and reference degrees.
