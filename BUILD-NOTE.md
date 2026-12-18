# Build note — DummyContact 1.0.0-rc.2

Release candidate for Muse re-audit. Not approved for production or Karn device acceptance.

## Base integrity

Built from Muse's downloaded rc.1:
- 61,668,331 bytes; SHA-256 66ae4df416467b8481e1a9e3c61c4ec9be23e1fdf0c488c0204f4cf55417bab2.
- Original internal manifest checked before modification.
- Logo C retained byte-for-byte. SHA-256 770b81e4f38c9df95656e7f1ea4abe16cc833119ff97fd12ab002ef28a9311e8.

## Commands

Node 24, Python 3; npm install lockfile retained with version bump.
```sh
npm ci
npm run verify
python3 scripts/validate-data.py
npm run audit:countries
npm run audit:browser
npm run audit:lighthouse
```

Results in TEST-REPORT.md and logs under evidence/. Verification includes custom design/security lint (not general ESLint), TypeScript, Node unit tests, Vite production build and static page generation.

## Changes

- Binary gzip suffix .pack avoids accidental double decompression by HTTP encodings; logical country and reverse prefix groups are lazy-loaded and decoded client-side.
- Lossless migration of all original searchable records and reverse keys with SHA-256 comparison; no postal coverage drop.
- AE gazetteer city/emirate locations, no postal key invented.
- Onomaverse attested name packs and explicit Faker fallback provenance.
- All 125 bank entries render a masked account; source metadata and honest fallback labels are shipped.
- No Work section, no provider selector, reserved-domain email, copy/export/history and approved Logo C retained.

## Deployment

dist/ static output: Vite + TS, no server, no external runtime data. Data files reduced from 33,664 / 346,498,078 bytes to 3,239 / 51,588,048 bytes. Build output actual file count/size listed in TEST-REPORT.md. Package is materially smaller; no claim of verified Vercel Hobby deployment or free-tier eligibility. Monthly update workflow is review-only; workflow itself is not executed here.

## Acceptance boundaries

Strict 125/125 real local account length/grouping and genuine bank for every territory are not met. Some territories have no bank; source-supported ranges do not establish one national account form. All such gaps are explicit in DATA-COVERAGE.md. Do not accept candidate as final. No production domain or real deployment performed. Karn phone acceptance last.
