<div align="center">

<img src="public/icons/logo-192.png" width="112" height="112" alt="DummyContact logo">

# DummyContact

**Fake address from ZIP code — a full synthetic contact, built around a real postal area.**

Enter a ZIP or postal code, pick the matching place, and DummyContact builds a complete test contact around it: person, email, phone, address, location and bank details that all agree with each other. Everything runs in your browser. No account, no uploads, no tracking.

[![Live site](https://img.shields.io/badge/Live-dummycontact.vercel.app-0066cc?style=for-the-badge)](https://dummycontact.vercel.app)
[![Countries](https://img.shields.io/badge/Countries-125-1d1d1f?style=for-the-badge)](#coverage)
[![Postal records](https://img.shields.io/badge/Postal%20records-4.8M-1d1d1f?style=for-the-badge)](#coverage)
[![Privacy](https://img.shields.io/badge/100%25-In--browser-1d1d1f?style=for-the-badge)](#privacy)
[![Data](https://img.shields.io/badge/Data-GeoNames postal data; postal format rules from PostcodeDog (CC BY 4.0)%20CC%20BY-1d1d1f?style=for-the-badge)](#credits)

[Open DummyContact](https://dummycontact.vercel.app) · [Privacy](https://dummycontact.vercel.app/privacy/) · [Terms](https://dummycontact.vercel.app/terms/) · [Credits](https://dummycontact.vercel.app/credits/)

</div>

## Screenshots

| Phone — light | Phone — dark |
| --- | --- |
| <img src="evidence/phone-light.png" width="300" alt="DummyContact on phone, light theme"> | <img src="evidence/phone-dark.png" width="300" alt="DummyContact on phone, dark theme"> |

<img src="evidence/desktop-light-viewport.png" alt="DummyContact on desktop, light theme">

## Why DummyContact

Most fake-address generators start from a country and hand you fields that disagree with each other. DummyContact starts from the **ZIP code**:

1. Type a postal code — `90210`, `1000`, `SW1A`, `110001`.
2. Every real place using that code appears, best match first. The same code exists in many countries; you pick the right one.
3. A full contact is generated around that exact place, so city, state, country, timezone, currency, language, calling code and bank all match.

Built for developers, QA testers, form testing, demos and sample data — anywhere you need realistic contact data that is not a real person.

## Features

| Feature | Detail |
| --- | --- |
| ZIP-first search | Reverse postal index across 124 searchable countries; exact matches first, leading zeros and alphanumeric codes preserved |
| Country and Random modes | Generate from any of 125 countries, or let the site pick |
| Man / Woman / Random | Local name lists per country, respecting your selection |
| One-tap copy | Tap any field, or its copy icon, to copy it. Copy all and Copy JSON included |
| Bulk export | Up to 500 contacts as CSV, JSON, vCard or TXT, generated in a Web Worker |
| Reproducible seeds | Same seed + same place + same dataset version = same contact |
| Local history | Optional, stored only in your browser (IndexedDB), clearable anytime |
| Dark and light themes | Clean Apple-style design, symmetrical layout, no clutter |
| Static country pages | Real format data and example codes per country, plus US state pages |
| No backend | Static site, lazy-loaded data shards, no API keys, no login |

## What a contact contains

- **Person** — first name, last name, gender, birthday, age, username
- **Contact** — email on a reserved test domain, phone, calling code
- **Address** — street, unit, city, state/province, ZIP/postal code, country, full address
- **Location** — postal-area latitude and longitude, timezone, currency, language
- **Bank** — real major local bank name, account shown as first 4 digits plus mask in the country's real length and grouping, account type, currency

## Coverage

- **125 countries** generate contacts; **124 are ZIP-searchable** from 4,833,159 deduplicated postal records.
- Tier A (US, GB, CA, AU, DE, FR, NL, CH, SE, NO, DK, IE, NZ, SG, JP) has the most polished locale packs; Tier B and C follow the same engine with honest coverage labels.
- GB, CA and NL use full-code datasets. UAE has no public postal-code system in the source data, so it generates in Country/Random mode with postal shown as not applicable — never invented.
- Person names come from real local name lists; where a dedicated pack does not exist yet, the fallback is labelled in the data.

See [DATA-COVERAGE.md](DATA-COVERAGE.md) for exact per-country counts.

## Privacy

- Generation is **100% browser-local**. Generated contacts never leave your device.
- No accounts, no analytics, no ad SDKs, no third-party runtime requests, no external fonts.
- History and preferences live in your browser only and can be cleared in the app.
- Email addresses use reserved `@example.net` / `@example.org` domains that can never receive mail.
- Phone numbers are masked format examples, except verified fiction ranges such as NANP `555-01xx`.
- No SSN or national ID, no card number/expiry/CVV, no full bank account number, routing number or IBAN is ever generated.
- Synthetic test data only — not for KYC, billing, delivery or identity verification.

## Tech stack

- **Vite + vanilla TypeScript** — static site, near-zero runtime dependencies
- **CSS design tokens** — one accent colour, hairline borders, Lucide icons, self-hosted Inter
- **GeoNames postal data** — build-time pipeline into lazy-loaded gzip JSON shards with a reverse postal index
- **Web Workers** for bulk generation, **IndexedDB** for local history
- **Vitest, Playwright, axe-core, Lighthouse** in the verification pipeline
- **Vercel** static hosting with strict CSP and security headers

## Run locally

```sh
npm ci
npm run dev
```

Verify everything (lint, typecheck, tests, production build):

```sh
npm run verify
```

More checks:

```sh
npm run audit:browser
npm run audit:countries
npm run audit:lighthouse
python3 scripts/validate-data.py
```

## Project structure

```text
src/            App code — engine, UI, schema, storage, worker
public/data/    Postal shards and reverse index (lazy-loaded)
public/locales/ Per-country name and street packs
public/icons/   Logo, favicon, manifest and OG images
scripts/        Data pipeline, page generation, audits
tests/          Engine and data tests
evidence/       Screenshots and audit reports
```

## Credits

- Postal data: [GeoNames](https://www.geonames.org/) (CC BY). UK full dataset: Royal Mail copyright and database right.
- Name frequency data: Faker locales and Onomaverse country lists (CC BY 4.0), with fallback provenance labelled per pack.
- Icons: [Lucide](https://lucide.dev/). Font: Inter.

## Author

Built by [Sudipto Kumar](https://github.com/SudiptoKumar) — [Portfolio](https://sudiptokumar.vercel.app) · [X](https://x.com/SudiptoKarn) · [LinkedIn](https://www.linkedin.com/in/sudipto-kumar)

<div align="center">

**[dummycontact.vercel.app](https://dummycontact.vercel.app)**

</div>
