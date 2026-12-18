# Data coverage — 1.0.0-rc.2

Source: GeoNames postal snapshot downloaded 2026-12-18, CC BY 4.0 (postal archive readme); GB full data Royal Mail copyright and database right 2022. Original Muse baseline 125 countries / 1,836,428 records. GB, CA and NL full-code archives replace partial baseline data; 178,171 AE coordinate-grid identifiers are excluded; seven real AE place/emirate records from the GeoNames gazetteer enable contact generation without postal codes. No rc.1 postal records dropped. One unusable LT row was excluded in rc.1. Coordinates describe postal areas or AE city centres, not dwelling locations.

## Packed data

4,833,159 deduplicated searchable records; 124 postal-searchable countries; 125 contact-generation countries. Original 33,664 files / 346,498,078 bytes replaced with 3,239 files / 51,588,048 bytes (2,778 country packs, 460 reverse packs, manifest). The migration compared each original logical JSON shard and recovered shard using SHA-256. Full reverse lookup validator also passed.

## Bank and name coverage — important limitations

All 125 entries emit a four-digit prefix followed by literal dots, with no full account ever created. The groups listed below are account-component templates, not banking credentials. Documented formats are representative examples (often one institution or payment guide), not verified universal national or bank-specific formats. 32 explicitly labelled Reference format entries have no sufficiently verified exact format. Eight documented range examples do not establish bank-specific length/grouping. **Strict 125/125 exact real bank-format coverage is NOT VERIFIED and unmet.** No false universal claims.

122 of 125 entries have named banks (including IO Community Bank), but independent bank-operation verification for every retained name is NOT VERIFIED. HM is uninhabited, GS has no permanent population and no local bank documented, and PN government Treasurer handles some banking services but is not a bank; the servicing bank remains unverified. These three entries are explicitly labelled rather than inventing a bank. Evidence URLs and notes are in evidence/sources/bank-coverage.json; underlying registry metadata in registry-formats.json. No source account values retained.

Name coverage: 60 country-attested Onomaverse name packs (CC BY 4.0, selected and trimmed), 11 country-specific Faker packs, 35 related-language packs, 19 generic packs. The latter 54 lack enough attested male/female/surname entries in the pinned Onomaverse release and lack a dedicated Faker locale; they are labelled in UI and exported contacts. Country-specific name lists are not individual identities. Street labels remain synthetic fixtures and are not evidence of deliverable locations.

## Country-by-country matrix

| Country | Tier | Muse raw | Searchable | Packed files | Largest pack bytes | Bank/serving institution | Mask groups | Format status | Name coverage |
|---|---|---:|---:|---:|---:|---|---|---|---|
| AU | A | 18,566 | 18,559 | 73 | 16,275 | Commonwealth Bank | 8 | Documented bank format | Country locale |
| CA | A | 1,657 | 900,676 | 141 | 134,390 | RBC Royal Bank | 7 | Documented bank format | Attested country names |
| CH | A | 4,526 | 4,485 | 1 | 67,320 | UBS | 5 4 3 | Documented example | Attested country names |
| DE | A | 23,296 | 23,295 | 96 | 11,157 | Deutsche Bank | 10 | Documented example | Attested country names |
| DK | A | 1,159 | 1,159 | 1 | 15,755 | Danske Bank | 10 | Documented example | Attested country names |
| FR | A | 51,611 | 51,586 | 96 | 14,015 | BNP Paribas | 11 | Documented account component | Attested country names |
| GB | A | 27,450 | 1,839,678 | 188 | 395,937 | NatWest | 8 | Documented example | Attested country names |
| IE | A | 139 | 139 | 1 | 2,699 | Bank of Ireland | 8 | Documented example | Attested country names |
| JP | A | 146,883 | 146,447 | 100 | 42,346 | MUFG Bank | 7 | Documented example | Attested country names |
| NL | A | 4,334 | 468,791 | 90 | 117,497 | ING | 3 2 2 3 | Documented example | Attested country names |
| NO | A | 5,132 | 5,132 | 100 | 1,003 | DNB | 7 | Documented account component | Attested country names |
| NZ | A | 1,738 | 1,738 | 1 | 22,106 | ANZ New Zealand | 7-3 | Documented account component | Related-language locale |
| SE | A | 18,887 | 18,887 | 86 | 2,117 | Swedbank | 7 | Documented bank format | Attested country names |
| SG | A | 121,154 | 121,154 | 83 | 34,050 | DBS Bank | 3-1-6 | Documented bank format | Attested country names |
| US | A | 41,490 | 41,490 | 100 | 9,136 | Wells Fargo | 10 | Documented range example | Attested country names |
| AE | B | 178,171 | 0 | 0 | 0 | Emirates NBD | 16 | Documented example | Attested country names |
| AT | B | 18,890 | 18,680 | 79 | 14,492 | Erste Bank | 11 | Documented example | Attested country names |
| BE | B | 2,785 | 2,785 | 1 | 41,552 | KBC Bank | 9 | Documented example | Attested country names |
| BR | B | 5,525 | 5,525 | 85 | 4,293 | Banco do Brasil | 12 | Documented example | Attested country names |
| CZ | B | 15,507 | 15,507 | 59 | 12,320 | Česká spořitelna | 6-10 | Documented account component | Attested country names |
| ES | B | 37,867 | 37,867 | 52 | 59,747 | Banco Santander | 2 10 | Documented example | Attested country names |
| FI | B | 3,576 | 3,576 | 1 | 51,194 | Nordea | 11 | Documented account component | Attested country names |
| IN | B | 155,570 | 155,541 | 69 | 47,940 | State Bank of India | 9 | Documented account component | Attested country names |
| IT | B | 18,415 | 18,415 | 93 | 7,998 | Intesa Sanpaolo | 12 | Documented account component | Attested country names |
| KR | B | 35,583 | 35,583 | 59 | 7,757 | KB Kookmin Bank | 6-2-6 | Documented example | Country locale |
| MX | B | 144,655 | 144,651 | 96 | 71,665 | BBVA México | 11 | Reference format | Attested country names |
| PL | B | 72,899 | 72,898 | 99 | 36,364 | PKO Bank Polski | 16 | Documented account component | Attested country names |
| PT | B | 206,942 | 206,942 | 79 | 48,109 | Caixa Geral de Depósitos | 11 | Documented account component | Attested country names |
| ZA | B | 3,920 | 3,920 | 1 | 27,945 | Standard Bank | 10 | Documented range example | Attested country names |
| AD | C | 7 | 7 | 1 | 240 | Andbank | 12 | Documented example | Related-language locale |
| AI | C | 1 | 1 | 1 | 67 | National Commercial Bank of Anguilla | 10 | Reference format | Generic locale |
| AL | C | 494 | 494 | 1 | 7,210 | Banka Kombëtare Tregtare | 16 | Documented example | Attested country names |
| AM | C | 772 | 772 | 1 | 10,957 | Ameriabank | 12 | Documented range example | Country locale |
| AR | C | 20,260 | 20,260 | 67 | 12,462 | Banco Nación | 13 | Documented account component | Attested country names |
| AS | C | 1 | 1 | 1 | 69 | Territorial Bank of American Samoa | 10 | Reference format | Generic locale |
| AX | C | 37 | 37 | 1 | 687 | Bank of Åland | 11 | Reference format | Related-language locale |
| AZ | C | 1,186 | 1,186 | 1 | 16,250 | ABB | 20 | Documented example | Attested country names |
| BD | C | 1,349 | 1,349 | 1 | 19,729 | Sonali Bank | 13 | Documented range example | Attested country names |
| BG | C | 5,304 | 5,300 | 86 | 5,032 | UniCredit Bulbank | 10 | Documented example | Attested country names |
| BM | C | 133 | 133 | 1 | 910 | Butterfield Bank | 10 | Reference format | Generic locale |
| BY | C | 3,133 | 3,132 | 1 | 47,063 | Belarusbank | 20 | Documented example | Related-language locale |
| CC | C | 1 | 1 | 1 | 93 | Commonwealth Bank | 8 | Reference format | Generic locale |
| CL | C | 346 | 346 | 1 | 7,536 | BancoEstado (non-CuentaRUT test) | 10 | Reference format | Attested country names |
| CN | C | 2,352 | 2,352 | 1 | 28,616 | Bank of China | 19 | Documented example | Attested country names |
| CO | C | 3,681 | 3,681 | 1 | 46,625 | Bancolombia | 11 | Documented bank format | Attested country names |
| CR | C | 473 | 473 | 1 | 8,077 | Banco Nacional de Costa Rica | 14 | Documented example | Attested country names |
| CX | C | 1 | 1 | 1 | 84 | Commonwealth Bank | 8 | Reference format | Generic locale |
| CY | C | 1,127 | 1,127 | 1 | 13,593 | Bank of Cyprus | 16 | Documented example | Attested country names |
| DO | C | 544 | 544 | 1 | 5,767 | Banreservas | 20 | Documented example | Related-language locale |
| DZ | C | 15,951 | 15,951 | 48 | 14,272 | Banque Nationale d’Algérie | 10 | Documented account component | Attested country names |
| EC | C | 1,225 | 1,225 | 1 | 19,507 | Banco Pichincha | 10 | Reference format | Attested country names |
| EE | C | 5,398 | 5,398 | 49 | 5,079 | Swedbank | 14 | Documented example | Attested country names |
| FK | C | 1 | 1 | 1 | 72 | Standard Chartered | 12 | Documented example | Related-language locale |
| FM | C | 4 | 4 | 1 | 127 | Bank of the Federated States of Micronesia | 10 | Reference format | Generic locale |
| FO | C | 130 | 130 | 1 | 1,904 | BankNordik | 10 | Documented example | Related-language locale |
| GF | C | 77 | 77 | 1 | 696 | BRED Banque Populaire | 11 | Documented shared format | Related-language locale |
| GG | C | 14 | 14 | 1 | 280 | Butterfield Bank | 8 | Documented shared format | Related-language locale |
| GI | C | 1 | 1 | 1 | 67 | Gibraltar International Bank | 4 8 3 | Documented example | Related-language locale |
| GL | C | 33 | 33 | 1 | 701 | GrønlandsBANKEN | 10 | Documented example | Related-language locale |
| GP | C | 105 | 105 | 1 | 968 | BRED Banque Populaire | 11 | Documented shared format | Related-language locale |
| GS | C | 1 | 1 | 1 | 93 | No local bank documented | 8 | Reference format | Generic locale |
| GT | C | 548 | 548 | 1 | 8,214 | Banco Industrial | 20 | Documented example | Attested country names |
| GU | C | 21 | 21 | 1 | 326 | Bank of Guam | 10 | Reference format | Generic locale |
| HK | C | 1 | 1 | 1 | 93 | HSBC Hong Kong | 8 | Documented range example | Attested country names |
| HM | C | 1 | 1 | 1 | 94 | No local bank (uninhabited) | 8 | Reference format | Generic locale |
| HN | C | 38 | 38 | 1 | 963 | Banco Atlántida | 20 | Documented example | Related-language locale |
| HR | C | 6,774 | 6,774 | 20 | 8,565 | Zagrebačka banka | 10 | Documented example | Attested country names |
| HT | C | 236 | 236 | 1 | 4,200 | Unibank | 10 | Reference format | Related-language locale |
| HU | C | 3,571 | 3,571 | 1 | 51,294 | OTP Bank | 1 8 8 | Documented example | Attested country names |
| ID | C | 81,058 | 81,058 | 83 | 39,590 | Bank Mandiri | 13 | Reference format | Attested country names |
| IM | C | 87 | 87 | 1 | 794 | Isle of Man Bank | 8 | Documented shared format | Related-language locale |
| IO | C | 1 | 1 | 1 | 81 | Community Bank (Diego Garcia) | 10 | Reference format | Generic locale |
| IS | C | 195 | 195 | 1 | 2,555 | Landsbankinn | 2 6 6 4 | Documented example | Attested country names |
| JE | C | 5 | 5 | 1 | 121 | NatWest International | 8 | Documented shared format | Related-language locale |
| KE | C | 890 | 890 | 1 | 13,323 | KCB Bank | 12 | Documented range example | Related-language locale |
| LI | C | 13 | 13 | 1 | 328 | Liechtensteinische Landesbank | 12 | Documented example | Related-language locale |
| LK | C | 1,837 | 1,837 | 1 | 27,338 | Bank of Ceylon | 10 | Documented bank format | Related-language locale |
| LT | C | 21,870 | 21,864 | 90 | 5,381 | SEB Bank | 11 | Documented example | Attested country names |
| LU | C | 4,519 | 4,519 | 1 | 40,900 | Spuerkeess | 13 | Documented example | Attested country names |
| LV | C | 6,101 | 6,070 | 1 | 60,052 | Swedbank | 13 | Documented account component | Country locale |
| MA | C | 1,325 | 1,325 | 1 | 20,830 | Attijariwafa Bank | 16 | Documented account component | Attested country names |
| MC | C | 29 | 29 | 1 | 419 | CMB Monaco | 11 2 | Documented example | Related-language locale |
| MD | C | 1,753 | 1,753 | 1 | 25,023 | maib | 18 | Documented example | Country locale |
| MH | C | 2 | 2 | 1 | 95 | Bank of the Marshall Islands | 10 | Reference format | Generic locale |
| MK | C | 220 | 220 | 1 | 3,562 | Komercijalna Banka | 12 | Documented account component | Country locale |
| MN | C | 354 | 354 | 1 | 5,759 | Khan Bank | 4 4 4 | Documented example | Related-language locale |
| MO | C | 1 | 1 | 1 | 94 | Banco Nacional Ultramarino | 10 | Reference format | Attested country names |
| MP | C | 3 | 3 | 1 | 115 | Bank of Guam | 10 | Reference format | Generic locale |
| MQ | C | 100 | 100 | 1 | 921 | BRED Banque Populaire | 11 | Documented shared format | Related-language locale |
| MT | C | 73 | 73 | 1 | 1,697 | Bank of Valletta | 18 | Documented example | Attested country names |
| MW | C | 491 | 491 | 1 | 6,213 | National Bank of Malawi | 10 | Reference format | Related-language locale |
| MY | C | 2,818 | 2,814 | 1 | 22,955 | Maybank | 12 | Documented bank format | Attested country names |
| NC | C | 52 | 52 | 1 | 940 | Banque Calédonienne d’Investissement | 11 | Documented shared format | Related-language locale |
| NF | C | 1 | 1 | 1 | 83 | Commonwealth Bank | 8 | Reference format | Related-language locale |
| NR | C | 1 | 1 | 1 | 60 | Bendigo Bank | 10 | Reference format | Generic locale |
| NU | C | 1 | 1 | 1 | 61 | Kiwibank | 7-3 | Reference format | Generic locale |
| PA | C | 729 | 729 | 1 | 11,079 | Banco General | 10 | Reference format | Attested country names |
| PE | C | 96,943 | 96,942 | 25 | 117,488 | Banco de Crédito del Perú | 20 | Documented example | Attested country names |
| PF | C | 207 | 207 | 1 | 2,957 | Banque de Tahiti | 11 | Documented shared format | Related-language locale |
| PH | C | 2,317 | 2,316 | 1 | 35,531 | BDO Unibank | 10 | Documented range example | Attested country names |
| PK | C | 2,563 | 2,563 | 1 | 39,725 | Habib Bank Limited | 16 | Documented example | Related-language locale |
| PM | C | 2 | 2 | 1 | 113 | Caisse d’Épargne | 11 | Documented shared format | Related-language locale |
| PN | C | 1 | 1 | 1 | 100 | Government Treasurer (banking service; not a bank) | 7-3 | Reference format | Generic locale |
| PR | C | 177 | 177 | 1 | 2,257 | Banco Popular de Puerto Rico | 10 | Reference format | Attested country names |
| PW | C | 1 | 1 | 1 | 61 | Bank of Guam | 10 | Reference format | Generic locale |
| PY | C | 8,644 | 8,644 | 18 | 14,485 | Banco Continental | 10 | Reference format | Related-language locale |
| RE | C | 152 | 152 | 1 | 1,043 | BRED Banque Populaire | 11 | Documented shared format | Related-language locale |
| RO | C | 37,915 | 37,915 | 47 | 12,004 | Banca Transilvania | 16 | Documented account component | Country locale |
| RS | C | 1,155 | 1,155 | 1 | 17,629 | Banca Intesa | 15 | Documented account component | Attested country names |
| RU | C | 43,538 | 43,538 | 37 | 41,751 | Sberbank | 20 | Documented example | Attested country names |
| SI | C | 556 | 556 | 1 | 8,357 | NLB | 10 | Documented account component | Attested country names |
| SJ | C | 8 | 8 | 1 | 236 | DNB | 7 | Reference format | Related-language locale |
| SK | C | 5,233 | 5,233 | 24 | 4,586 | Slovenská sporiteľňa | 6-10 | Documented account component | Country locale |
| SM | C | 26 | 26 | 1 | 382 | Cassa di Risparmio della Repubblica di San Marino | 12 | Documented account component | Related-language locale |
| TC | C | 1 | 1 | 1 | 83 | Scotiabank | 10 | Reference format | Generic locale |
| TH | C | 903 | 903 | 1 | 13,071 | Bangkok Bank | 10 | Documented range example | Country locale |
| TR | C | 36,307 | 36,307 | 82 | 15,444 | Ziraat Bankası | 16 | Documented account component | Attested country names |
| UA | C | 29,571 | 29,571 | 90 | 11,595 | PrivatBank | 19 | Documented example | Country locale |
| UY | C | 1,964 | 1,964 | 1 | 23,267 | Banco República | 14 | Documented bank format | Attested country names |
| VA | C | 1 | 1 | 1 | 76 | Institute for the Works of Religion | 15 | Documented example | Related-language locale |
| VI | C | 16 | 16 | 1 | 248 | FirstBank | 10 | Reference format | Generic locale |
| VN | C | 14 | 14 | 1 | 506 | Vietcombank | 8 | Documented example | Country locale |
| WF | C | 3 | 3 | 1 | 152 | BNP Paribas Nouvelle-Calédonie | 11 | Documented shared format | Related-language locale |
| WS | C | 1 | 1 | 1 | 84 | National Bank of Samoa | 10 | Reference format | Generic locale |
| YT | C | 21 | 21 | 1 | 462 | BRED Banque Populaire | 11 | Documented shared format | Related-language locale |

## Fallback countries

- Related-language locale (35): AD, AX, BY, DO, FK, FO, GF, GG, GI, GL, GP, HN, HT, IM, JE, KE, LI, LK, MC, MN, MQ, MW, NC, NF, NZ, PF, PK, PM, PY, RE, SJ, SM, VA, WF, YT.
- Generic locale (19): AI, AS, BM, CC, CX, FM, GS, GU, HM, IO, MH, MP, NR, NU, PN, PW, TC, VI, WS.

Reference-format banking countries: AI, AS, AX, BM, CC, CL, CX, EC, FM, GS, GU, HM, HT, ID, IO, MH, MO, MP, MW, MX, NF, NR, NU, PA, PN, PR, PW, PY, SJ, TC, VI, WS.

Source provenance, release hashes, source notes and country-level name counts are in evidence/sources/. Monthly refresh is review-only; no automatic deployment.
