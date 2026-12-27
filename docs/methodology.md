# Methodology & Astronomical Conventions

## Core Parameters
- **Target Runtime:** Windows 10/11 (64-bit) Portable `.exe` (100% offline client-side execution).
- **Reference Epoch:** J2000.0 (`JD 2451545.0`).
- **Zodiac Convention:** Tropical ecliptic longitude (`0°–360°`, starting at the vernal equinox `0° Aries`).
- **Coordinate System:** Geocentric apparent ecliptic longitudes for classical planets, Sun, and Moon; local horizon transform uses geographic latitude, longitude, and UTC offset for Ascendant (`ASC`) and Midheaven (`MC`).
- **3D Celestial Orrery (`v4.0.0`):** Heliocentric Keplerian orbital elements projected onto a perspective 3D camera plane with inclined orbits for Mercury through Saturn plus a geocentric lunar ring.
- **Natal Aspect Wheel (`v4.0.0`):** Circular 12-house division anchored at computed `ASC` with standard Ptolemaic aspect orbs (`0° ±8°`, `60° ±6°`, `90° ±7°`, `120° ±7°`, `180° ±8°`).
- **Moon Phase Engine:** Synodic lunar cycle anchored to the J2000 new moon reference (`2000-01-06 18:14 UTC`, `29.530588853` days) with illumination percentage `(1 - cos(elongation)) / 2`.
- **Retrograde Detection:** Computed from sign of the daily geocentric ecliptic longitude delta (`Δλ / Δt < 0`).

## Independent Verification
Cosmoborn's internal test suite verifies:
- `toJD` J2000.0 epoch and Gregorian/Julian transition boundary
- `gst` sidereal time J2000.0 reference and daily sidereal increment
- All 12 solar zodiac boundary dates
- Known lunar phase dates (e.g., `2000-01-06` New Moon, `2000-01-21` Full Moon)
- Horizon altitude proof for Ascendant (`|alt(ASC)| < 0.15°`) and polar latitude fallback
- Known retrograde window (`2024-04-10` Mercury retrograde)

If you verify a chart against Swiss Ephemeris or NASA JPL Horizons and observe a discrepancy, please open an **Ephemeris Discrepancy** issue with exact UTC timestamp, latitude, longitude, and reference degrees.
