# Broken e-invoices

**<!--n-->51<!--/n--> deliberately broken German e-invoices for testing, each with a corrected version.** XRechnung (UBL and CII) and ZUGFeRD / Factur-X.

[Deutsche Fassung](README.md)

Each file contains one realistic mistake: a missing field, a total that is off by one cent, a decimal comma. **<!--ja-->12<!--/ja--> of them pass the reference validators anyway**, including an invoice dated 2072 and a PDF that shows a different amount than its embedded data. See groups E and F.

Every folder holds `kaputt.xml` (broken), `korrigiert.xml` (corrected) and a German explanation with a diff. [`faelle.json`](faelle.json) lists all cases with the expected verdict (`pruefer_akzeptiert`) and rule codes (`meldungen`), so you can use them in automated tests.

Expected results come from the [KoSIT validator](https://github.com/itplr-kosit/validator) 1.6.3 with the XRechnung 3.0.2 configuration (2026-08-31) for XML and [Mustang](https://github.com/ZUGFeRD/mustangproject) 2.27.0 for PDF. Reproduce them with `python3 scripts/pruefen.py` (Python and Java required).

<!-- faelle -->

### A: Broken file

| Case | Error | Validator | Codes |
|---|---|---|---|
| [A01](faelle/a01-und-zeichen/) | Unescaped ampersand in a company name | ❌ rejects | not well-formed |
| [A02](faelle/a02-falsche-kodierung/) | Latin-1 bytes in a file declared as UTF-8 | ❌ rejects | not well-formed |
| [A03](faelle/a03-abgeschnitten/) | Truncated file | ❌ rejects | not well-formed |
| [A04](faelle/a04-komma-statt-punkt/) | Decimal comma instead of a decimal point | ❌ rejects | schema error |
| [A05](faelle/a05-deutsches-datum/) | German date format | ❌ rejects | schema error |
| [A06](faelle/a06-falsche-reihenfolge/) | Valid elements in the wrong order | ❌ rejects | schema error |
| [A07](faelle/a07-waehrung-fehlt-am-betrag/) | Amount without currencyID | ❌ rejects | schema error |
| [A08](faelle/a08-falscher-namensraum/) | Wrong XML namespace | ❌ rejects | no matching scenario |
| [A09](faelle/a09-alte-xrechnung-version/) | Outdated XRechnung specification identifier | ❌ rejects | no matching scenario |
| [A10](faelle/a10-cii-datumsformat/) | CII date with hyphens | ❌ rejects | `CII-DT-097`, `BR-TMP-7` |

### B: Missing mandatory data

| Case | Error | Validator | Codes |
|---|---|---|---|
| [B01](faelle/b01-kaeuferreferenz-fehlt/) | Buyer reference missing | ❌ rejects | `BR-DE-15` |
| [B02](faelle/b02-kontakt-fehlt/) | Seller contact missing | ❌ rejects | `BR-DE-2` |
| [B03](faelle/b03-telefon-fehlt/) | Seller phone number missing | ❌ rejects | `BR-DE-6`, `BR-DE-27` |
| [B04](faelle/b04-ort-fehlt/) | Buyer city missing | ❌ rejects | `BR-DE-8` |
| [B05](faelle/b05-steuernummer-fehlt/) | No seller tax number or VAT ID | ❌ rejects | `BR-DE-16`, `BR-S-02`, `BR-CO-26` |
| [B06](faelle/b06-rechnungsnummer-leer/) | Empty invoice number | ❌ rejects | `BR-02`, `PEPPOL-EN16931-R008` |
| [B07](faelle/b07-iban-fehlt/) | Credit transfer without an account | ❌ rejects | `BR-DE-23-a`, `BR-61`, `BR-DE-19` |
| [B08](faelle/b08-zahlungsart-fehlt/) | Payment instructions missing | ❌ rejects | `BR-DE-1` |
| [B09](faelle/b09-elektronische-adresse-fehlt/) | Buyer electronic address missing | ❌ rejects | `PEPPOL-EN16931-R010` |
| [B10](faelle/b10-keine-position/) | Invoice without line items | ❌ rejects | schema error |
| [B11](faelle/b11-cii-kaeuferreferenz-fehlt/) | Buyer reference missing (CII) | ❌ rejects | `BR-DE-15` |

### C: Wrong arithmetic

| Case | Error | Validator | Codes |
|---|---|---|---|
| [C01](faelle/c01-cent-zu-viel/) | Off by one cent | ❌ rejects | `BR-CO-15` |
| [C02](faelle/c02-positionen-ungleich-summe/) | Line totals do not add up | ❌ rejects | `BR-CO-10`, `BR-CO-13` |
| [C03](faelle/c03-steuer-falsch-berechnet/) | VAT amount does not match the rate | ❌ rejects | `BR-CO-17`, `BR-S-09` |
| [C04](faelle/c04-drei-nachkommastellen/) | Three decimal places in a total | ❌ rejects | `BR-DEC-23`, `UBL-DT-01` |
| [C05](faelle/c05-anzahlung-nicht-abgezogen/) | Prepaid amount not deducted | ❌ rejects | `BR-CO-16` |
| [C06](faelle/c06-rabatt-vergessen/) | Allowance missing from the totals | ❌ rejects | `BR-CO-11`, `BR-S-08` |
| [C07](faelle/c07-negativer-einzelpreis/) | Negative item price | ❌ rejects | `BR-27` |
| [C08](faelle/c08-cii-summe-falsch/) | Wrong grand total (CII) | ❌ rejects | `BR-CO-15`, `BR-CO-16` |

### D: Wrong codes and special cases

| Case | Error | Validator | Codes |
|---|---|---|---|
| [D01](faelle/d01-land-ausgeschrieben/) | Country name instead of ISO code | ❌ rejects | `BR-CL-14` |
| [D02](faelle/d02-ustid-ohne-de/) | VAT ID without country prefix | ❌ rejects | `BR-CO-09` |
| [D03](faelle/d03-kleinunternehmer-ohne-grund/) | VAT exemption without a reason | ❌ rejects | `BR-E-10` |
| [D04](faelle/d04-skonto-als-freitext/) | Malformed cash discount line | ❌ rejects | `BR-DE-18` |
| [D05](faelle/d05-lastschrift-ohne-mandat/) | Direct debit without a mandate reference | ❌ rejects | `PEPPOL-EN16931-R061` |
| [D06](faelle/d06-zeitraum-verdreht/) | Billing period ends before it starts | ❌ rejects | `BR-29` |
| [D07](faelle/d07-unbekannte-waehrung/) | Currency name instead of ISO code | ❌ rejects | `BR-CL-04`, `BR-CO-15` |

### E: Validator says yes, invoice is still wrong

| Case | Error | Validator | Codes |
|---|---|---|---|
| [E01](faelle/e01-iban-zahlendreher/) | IBAN with swapped digits | ⚠️ accepts | `BR-DE-19` |
| [E02](faelle/e02-leistungsdatum-fehlt/) | Supply date missing | ⚠️ accepts | `BR-DE-TMP-32` |
| [E03](faelle/e03-menge-mal-preis/) | Quantity times price does not match the line total | ⚠️ accepts | `PEPPOL-EN16931-R120` |
| [E04](faelle/e04-leistung-diverses/) | Meaningless item description | ⚠️ accepts | none |
| [E05](faelle/e05-faellig-vor-rechnungsdatum/) | Due date before the issue date | ⚠️ accepts | none |
| [E06](faelle/e06-datum-in-ferner-zukunft/) | Issue date in the year 2072 | ⚠️ accepts | none |
| [E07](faelle/e07-hinweis-widerspricht/) | Free-text note contradicts the data | ⚠️ accepts | none |
| [E08](faelle/e08-korrektur-ohne-bezug/) | Corrected invoice without a reference | ⚠️ accepts | `BR-DE-26` |
| [E09](faelle/e09-kleinunternehmer-mit-steuer/) | Small-business note but VAT charged | ⚠️ accepts | none |
| [E10](faelle/e10-einheit-stueck/) | Free-text unit instead of a UN/ECE code | ⚠️ accepts | `BR-CL-23` |

### F: ZUGFeRD PDF

| Case | Error | Validator | Codes |
|---|---|---|---|
| [F01](faelle/f01-pdf-ohne-xml/) | Plain PDF without embedded XML | ❌ rejects | invalid (Mustang) |
| [F02](faelle/f02-falscher-dateiname/) | Embedded XML has the wrong file name | ❌ rejects | invalid (Mustang) |
| [F03](faelle/f03-xml-abgeschnitten/) | Embedded XML is truncated | ❌ rejects | invalid (Mustang) |
| [F04](faelle/f04-bild-und-daten-verschieden/) | Visible PDF and embedded data disagree | ⚠️ accepts | none |
| [F05](faelle/f05-profil-minimum/) | ZUGFeRD profile MINIMUM | ⚠️ accepts | none |

<!-- /faelle -->

All companies, people and account numbers are fictional. Not affiliated with KoSIT or FeRD. [MIT license](LICENSE).

Built by [taxtello](https://taxtello.de), bookkeeping for freelancers in Germany.
