# DummyContact 1.0.0-rc.2

Candidate for Muse audit — not production approved. A static, browser-local synthetic test contact tool, with the approved Logo C and v9/v11-inspired design.

## Run

Node.js 24, npm, Python 3 for optional dataset refresh.

```sh
npm ci
npm run verify
npm run dev
```

Build output: dist/. Source data is committed under public/data. No backend, key, login or third-party runtime APIs. The library includes a local static audit server mimicking deployment headers and 404 behavior.

```sh
npm run build
npm run audit:browser
npm run audit:countries
npm run audit:lighthouse
python3 scripts/validate-data.py
```

The browser audit uses bundled Chromium on Linux by default; set CHROMIUM_PATH to a supported Chromium executable on other platforms. Browser clipboard permissions are granted only in automated test context. Actual user-agent clipboard requires a secure origin.

## Data

GeoNames postal data source, CC BY 4.0 (postal archive readme); UK full dataset Royal Mail copyright and database right 2022. Raw postal archives are not duplicated inside the ZIP; the full deduplicated records and lazy-loaded shards are included. The 125-country baseline is represented by 124 searchable countries plus seven AE place records in Country/Random mode; AE grid identifiers are excluded with disclosure. GB, CA and NL full files replace partial baseline codes. See DATA-COVERAGE.md for exact counts.

To refresh, run:

```sh
npm run data:refresh
npm run data:locales
npm run data:ae
npm run data:metadata
python3 scripts/validate-data.py
npm run verify
```

Monthly workflow downloads, validates and produces a reviewable candidate artifact; it does not automatically publish. Review licensing, record changes and deployment limits before adoption. Rebuilding name packs uses Faker plus pinned Onomaverse CC BY 4.0 country-frequency lists; fallback provenance is explicit. All street names are synthetic test labels, not verified deliverable locations.

## Security and safety

Email uses only reserved example.net/example.org domains; provider label is illustrative, not actual inbox. All phone numbers are masked unless a known local NANP fiction range is available. Bank output is only a 4-digit random prefix followed by literal mask characters, with an explicit Reference format label where verified format data is missing. No complete account number, card, government ID or routing-related field. Never use this tool for KYC, billing, delivery, verification or impersonation. Generated contacts remain local; history uses IndexedDB, preferences use local storage. Clear history in the dialog. Seed repeatability requires the same dataset, location, gender, algorithm version and reference date. No real account/inbox verification.

## Deploy

Vercel static build: npm run build, output dist. vercel.json specifies strict CSP and security headers. No deployment was performed in this environment. The data payload is now 3,239 files and 51,588,048 bytes, with lazy gzip bundles decoded using DecompressionStream. Modern browser support required. This fits a 100 MB source-size comparison; Vercel Hobby account eligibility, quotas and actual live deployment are NOT VERIFIED. Do not claim the proposed domain is reserved.

See BUILD-NOTE.md and TEST-REPORT.md for executed and unexecuted checks. Muse audits independently; Karn physical phone acceptance is last.

Initial performance: a small generated bootstrap contains only the default ZIP matches and locale, plus country/prefix catalog; full reverse/country shards are loaded only when needed. Production HTML includes a prerendered default synthetic fixture. The build generates per-country lightweight shard catalogs and recalculates the initial reference date. Browser generation after user selection is seeded or random as configured.
