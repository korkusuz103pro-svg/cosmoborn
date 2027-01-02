# Google Lighthouse Quality Gate Summary (`v4.1.1`)

Measured on `2027-01-02` against the live production Cloudflare Worker (`https://cosmoborn.cosmoborn-tr.workers.dev`) using headless Chromium (`--only-categories=performance,accessibility,best-practices,seo`).

## Scores (Target: `95–100` on Every Category)

| Route | Performance | Accessibility | Best Practices | SEO | Status |
| --- | :---: | :---: | :---: | :---: | :---: |
| **`/`** (Showcase Homepage) | **98** | **97** | **100** | **100** | PASS (`≥ 95`) |
| **`/lab`** (Zero-Install JPL DE440 Jury Demo) | **100** | **100** | **100** | **100** | PASS (`100/100`) |

## Core Web Vitals

| Metric | `/` (Homepage) | `/lab` (Jury Demo) | Good Threshold |
| --- | :---: | :---: | :---: |
| **FCP** (First Contentful Paint) | `1.0 s` | `1.0 s` | `≤ 1.8 s` |
| **LCP** (Largest Contentful Paint) | `1.0 s` | `1.0 s` | `≤ 2.5 s` |
| **TBT** (Total Blocking Time) | `170 ms` | `0 ms` | `≤ 200 ms` |
| **CLS** (Cumulative Layout Shift) | `0` | `0` | `≤ 0.1` |
| **Speed Index** | `2.5 s` | `1.1 s` | `≤ 3.4 s` |

## Notes
- **Zero External CDNs on `/lab`:** System font stack, inline SVG/Canvas rendering, local hashed CSS/JS served with `Cache-Control: public, max-age=31536000, immutable`.
- **Accessibility Improvements Applied (`89 → 97` on `/`, `100` on `/lab`):** Added explicit `role="tab"` + dynamic `aria-selected` on preview tabs, `role="group"` on the Turnstile container, and raised `.dl-badge.accent` foreground contrast to `#A8BCD6` (`>= 4.5:1` WCAG AA).
- **Live 3×3 Cross-Viewport / RTL Verification Matrix:** Verified across `1440×900`, `1280×720`, and `390×844` × `tr` / `en` / `ar` (`RTL`): `0` horizontal overflow, `0` nav/heading overlap, `0` Turkish/hybrid leaks in `en`/`ar`, `0` mobile touch targets `< 44px`, and `108` rendered DE440 checkpoints on `/lab` in every combination.
