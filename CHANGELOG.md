# Changelog

All notable changes to Cosmoborn releases are documented in this file.

## [4.0.0] — 2026-12-27 (Apex Edition · Windows-Only 1-Trial Release)
### Added
- **Interactive 3D Celestial Orrery:** Real-time 3D perspective Solar System synced to the birth Julian Day with drag-to-orbit, zoom, Saturn rings, Earth–Moon orbit, and clickable planet telemetry HUD. *(Time-lapse playback reserved for the Full Edition.)*
- **Precision Natal Aspect Geometry Wheel:** Circular 12-house zodiac wheel on `analiz.html` with ASC/MC axes, anti-overlap planet markers, retrograde `℞` badges, color-coded aspect chords, hover inspector, and `1200×1200` PNG export.
- **Blender 3D Photorealistic Map-Creation Cinema Intro:** Rendered in Blender 5.3 (AgX, EEVEE raytracing, Fog Glow compositor) to WebM/VP9 with brushed-brass armillary astrolabe, glowing Sun, procedural planets, Earth's Moon, and translucent Cassini-division Saturn rings, synced beneath a transparent live JD/LST/zodiac HUD.
- **Full-Bleed Edge-to-Edge Layout:** Zero side margins across both the Windows app and showcase website.
- **Full-DOM 30-Language Translation Engine:** Lossless `WeakMap` + `TreeWalker` + `MutationObserver` engine translating all 16 desktop pages and the full website (including RTL).
- **Local Sky Journal:** Personal reflections stamped automatically with real Moon phase and illumination %, stored 100% locally with Markdown/JSON export.

### Changed / Removed
- **Removed Sound Engine & `⌘K` Command Palette:** Silent-by-design observatory experience with a cleaner top navigation bar.
- **Harmonized Boot & Shutdown Palette:** Aligned boot and shutdown animations to the Warm Obsidian (`#0D0E11/#121316`) + Brass (`#D8A474`) + Ivory (`#F2EDE4`) palette.
- **Windows x64 Portable Only:** Retired macOS (`arm64`/`x64`) and Linux (`x64`) builds to focus exclusively on the hardened Windows 10/11 (64-bit) portable `.exe` evaluation release.
- **Zero Source Code Guarantee:** CI explicitly verifies zero source files exist in this repository.

## [3.5.0] — 2026-12-25 (Initial GitHub Release — Superseded)
- Interactive Discover Hub (Torch Ignition Ritual, Mood Crystal, Quiz Arena, 30 badges), 31 GPU transitions, 30 languages (incl. RTL), and zero-overflow UI.
