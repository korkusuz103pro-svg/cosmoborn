# Methodology & Astronomical Conventions

## Core Parameters
- **Reference Epoch:** J2000.0 (`JD 2451545.0`).
- **Zodiac Convention:** Tropical ecliptic longitude (`0°–360°`, starting at the vernal equinox `0° Aries`).
- **Coordinate System:** Geocentric apparent ecliptic longitudes for classical planets, Sun, and Moon; local horizon transform uses geographic latitude, longitude, and UTC offset for Ascendant (`ASC`) and Midheaven (`MC`).
- **Moon Phase Engine:** Synodic lunar cycle anchored to the J2000 new moon reference (`2000-01-06 18:14 UTC`, `29.530588853` days) with illumination percentage `(1 - cos(elongation)) / 2`.
- **Retrograde Detection:** Computed from sign of the daily geocentric ecliptic longitude delta (`Δλ / Δt < 0`).
- **House System:** 12 astrological houses covering all 7 classical luminaries/planets, anchored from computed `ASC`.

## Independent Verification
Cosmoborn's internal test suite verifies:
- `toJD` J2000.0 epoch and Gregorian/Julian transition boundary
- `gst` sidereal time J2000.0 reference and daily sidereal increment
- All 12 solar zodiac boundary dates
- Known lunar phase dates (e.g., `2000-01-06` New Moon, `2000-01-21` Full Moon)
- Horizon altitude proof for Ascendant (`|alt(ASC)| < 0.15°`) and polar latitude fallback
- Known retrograde window (`2024-04-10` Mercury retrograde)

If you verify a chart against Swiss Ephemeris or NASA JPL Horizons and observe a discrepancy, please open an **Ephemeris Discrepancy** issue with exact UTC timestamp, latitude, longitude, and reference degrees.
