# Test report — 1.0.0-rc.2

Executed on 2026-12-18, Linux workspace, Node.js 24.24.0. This is an engineering candidate, not production acceptance.

| Command | Result | Exit |
|---|---|---:|
| npm ci | Installed from lockfile | 0 |
| npm run verify | design/security lint, typecheck, 16/16 unit tests, Vite build, 71 static SEO pages + real 404 | 0 |
| python3 scripts/validate-data.py | 124 postal countries, 4,833,159 records, 460 reverse packs, 3,877,766 normalized postal keys | 0 |
| npm run audit:countries | 125/125 country generation and copy-JSON browser checks | 0 |
| npm run audit:browser | 16/16 scenario checks, including field clipboard, bulk exports, AE, ZIP, modes, theme, history, static pages, CSP | 0 |
| npm run audit:lighthouse | Mobile 99 performance / 100 accessibility / 100 best practices / 100 SEO | 0 |

Axe WCAG tags on home: zero violations in both themes (automated, not WCAG certification). Screenshots in evidence/ include phone 430px and desktop 1440px in light and dark, plus desktop viewport captures. Browser and Lighthouse run against a local production build with local security headers, not a live Vercel deployment. Logs are included verbatim in evidence/.

## Data and size proof

- 125 country options tested; 124 postal lookup countries; 7 AE city/emirate records in addition to 4,833,159 postal records. All original logical country and reverse shards hash-checked when repacked.
- public/data: 3,239 files, 51,588,048 actual bytes (formerly 33,664 files / 346,498,078 bytes).
- dist: 3,581 files, 52,861,292 summed regular-file bytes, excluding directory metadata.
- 125/125 bank masks tested for exactly four visible digits and declared shape. Format source statuses: 8 documented bank format, 20 documented account component, 45 documented example, 12 documented shared format, 8 documented range example, 32 reference format. Not equivalent to 125 independently verified local actual account layouts.
- 60 attested country name packs + 11 country locales = 71 dedicated; 35 related-language and 19 generic fallbacks. Every pack is labelled.
- Logo C SHA-256 identical to rc.1. Full artifact file sizes and hashes in MANIFEST.sizes.tsv and MANIFEST.sha256; the latter excludes itself. Outer ZIP detached hash supplied next to ZIP.

## NOT VERIFIED / unmet acceptance criteria

- 125/125 exact country/bank-specific account length and grouping: **unmet**. 32 reference formats and eight range samples lack exact bank-specific proof; additional documented example/component/shared formats are not universal. No full account is ever constructed or exported.
- Real bank names 125/125: **unmet** where no local bank documented (GS, HM) or service provided by non-bank Treasurer (PN). Independent current operating verification of every other institution NOT VERIFIED.
- Fully local name packs: 54 explicit fallbacks remain; authenticity of every listed name and independent locality verification NOT VERIFIED.
- Full WCAG 2.2 AA certification/manual keyboard/screen-reader/device accessibility, all viewport/browser compatibility, and visual parity with approved preview: NOT VERIFIED. Local automated scores do not certify accessibility.
- Vercel Hobby deployment/eligibility, transfer quotas, free hosting sustainability, custom domain ownership, real CDN compression and header behavior: NOT VERIFIED; no deployment attempted. Compressed source and build size measured, not live hosting proof.
- GitHub monthly refresh workflow in actual CI; licensing/legal clearance beyond distributed attributions; postal completeness and ground-truth delivery: NOT VERIFIED.
- Muse independent re-audit and Karn's physical phone test: PENDING. No production success claim.
