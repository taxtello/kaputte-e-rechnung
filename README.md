# Kaputte E-Rechnung

**<!--n-->51<!--/n--> absichtlich fehlerhafte E-Rechnungen zum Testen, jede mit Erklärung und korrigierter Fassung.** XRechnung (UBL und CII) und ZUGFeRD.

[English version](README.en.md)

Deine Software kann E-Rechnungen lesen? Dann gib ihr diese hier. Jede Datei hat genau einen Fehler, wie er im Alltag vorkommt: ein vergessenes Feld, ein Cent zu viel, ein Komma statt eines Punkts.

Das Überraschende: **<!--ja-->12<!--/ja--> dieser kaputten Rechnungen bestehen die Prüfung.** Der offizielle Prüfer sagt Ja, obwohl das Rechnungsdatum im Jahr 2072 liegt oder das PDF einen anderen Betrag zeigt als die Daten. Sie stehen in den Gruppen E und F.

## Loslegen

```bash
git clone https://github.com/DanielKa76/kaputte-e-rechnung
```

Zu jedem Fall gibt es einen Ordner mit `kaputt.xml` (oder `.pdf`), `korrigiert.xml` und einer Erklärung. Für automatische Tests stehen alle Fälle mit erwartetem Ergebnis in [`faelle.json`](faelle.json):

```python
import json
for fall in json.load(open("faelle.json", encoding="utf-8"))["faelle"]:
    ergebnis = mein_pruefer(fall["dateien"]["kaputt"])
    assert ergebnis.angenommen == fall["pruefer_akzeptiert"], fall["titel"]
```

## Alle Fälle

„Prüfer“ ist bei XML der [KoSIT-Validator](https://github.com/itplr-kosit/validator) mit der [XRechnung-Konfiguration](https://github.com/itplr-kosit/validator-configuration-xrechnung) 3.0.2 vom 31.08.2026, bei PDF [Mustang](https://github.com/ZUGFeRD/mustangproject) 2.27.0.

<!-- faelle -->

### A: Datei ist kaputt

| Fall | Fehler | Prüfer | Meldungen |
|---|---|---|---|
| [A01](faelle/a01-und-zeichen/) | Unmaskiertes &-Zeichen im Firmennamen | ❌ lehnt ab | kein lesbares XML |
| [A02](faelle/a02-falsche-kodierung/) | Umlaute in Latin-1, obwohl UTF-8 angegeben ist | ❌ lehnt ab | kein lesbares XML |
| [A03](faelle/a03-abgeschnitten/) | Datei bricht mitten im Text ab | ❌ lehnt ab | kein lesbares XML |
| [A04](faelle/a04-komma-statt-punkt/) | Betrag mit deutschem Komma | ❌ lehnt ab | Schemafehler |
| [A05](faelle/a05-deutsches-datum/) | Datum als TT.MM.JJJJ | ❌ lehnt ab | Schemafehler |
| [A06](faelle/a06-falsche-reihenfolge/) | Richtige Felder, falsche Reihenfolge | ❌ lehnt ab | Schemafehler |
| [A07](faelle/a07-waehrung-fehlt-am-betrag/) | Betrag ohne Währungsangabe | ❌ lehnt ab | Schemafehler |
| [A08](faelle/a08-falscher-namensraum/) | Falscher XML-Namensraum | ❌ lehnt ab | kein passendes Prüfszenario |
| [A09](faelle/a09-alte-xrechnung-version/) | Kennung einer alten XRechnung-Version | ❌ lehnt ab | kein passendes Prüfszenario |
| [A10](faelle/a10-cii-datumsformat/) | CII-Datum mit Bindestrichen | ❌ lehnt ab | `CII-DT-097`, `BR-TMP-7` |

### B: Pflichtangaben fehlen

| Fall | Fehler | Prüfer | Meldungen |
|---|---|---|---|
| [B01](faelle/b01-kaeuferreferenz-fehlt/) | Käuferreferenz fehlt | ❌ lehnt ab | `BR-DE-15` |
| [B02](faelle/b02-kontakt-fehlt/) | Ansprechpartner des Verkäufers fehlt | ❌ lehnt ab | `BR-DE-2` |
| [B03](faelle/b03-telefon-fehlt/) | Telefonnummer fehlt | ❌ lehnt ab | `BR-DE-6`, `BR-DE-27` |
| [B04](faelle/b04-ort-fehlt/) | Ort des Kunden fehlt | ❌ lehnt ab | `BR-DE-8` |
| [B05](faelle/b05-steuernummer-fehlt/) | Weder Steuernummer noch USt-IdNr. | ❌ lehnt ab | `BR-DE-16`, `BR-S-02`, `BR-CO-26` |
| [B06](faelle/b06-rechnungsnummer-leer/) | Rechnungsnummer ist leer | ❌ lehnt ab | `BR-02`, `PEPPOL-EN16931-R008` |
| [B07](faelle/b07-iban-fehlt/) | Überweisung ohne Konto | ❌ lehnt ab | `BR-DE-23-a`, `BR-61`, `BR-DE-19` |
| [B08](faelle/b08-zahlungsart-fehlt/) | Keine Zahlungsangaben | ❌ lehnt ab | `BR-DE-1` |
| [B09](faelle/b09-elektronische-adresse-fehlt/) | Elektronische Adresse des Kunden fehlt | ❌ lehnt ab | `PEPPOL-EN16931-R010` |
| [B10](faelle/b10-keine-position/) | Rechnung ohne Positionen | ❌ lehnt ab | Schemafehler |
| [B11](faelle/b11-cii-kaeuferreferenz-fehlt/) | Käuferreferenz fehlt (CII) | ❌ lehnt ab | `BR-DE-15` |

### C: Falsch gerechnet

| Fall | Fehler | Prüfer | Meldungen |
|---|---|---|---|
| [C01](faelle/c01-cent-zu-viel/) | Ein Cent zu viel | ❌ lehnt ab | `BR-CO-15` |
| [C02](faelle/c02-positionen-ungleich-summe/) | Positionen passen nicht zur Summe | ❌ lehnt ab | `BR-CO-10`, `BR-CO-13` |
| [C03](faelle/c03-steuer-falsch-berechnet/) | 19 % angegeben, 16 % gerechnet | ❌ lehnt ab | `BR-CO-17`, `BR-S-09` |
| [C04](faelle/c04-drei-nachkommastellen/) | Drei Nachkommastellen in der Summe | ❌ lehnt ab | `BR-DEC-23`, `UBL-DT-01` |
| [C05](faelle/c05-anzahlung-nicht-abgezogen/) | Anzahlung nicht abgezogen | ❌ lehnt ab | `BR-CO-16` |
| [C06](faelle/c06-rabatt-vergessen/) | Rabatt steht da, zählt aber nicht | ❌ lehnt ab | `BR-CO-11`, `BR-S-08` |
| [C07](faelle/c07-negativer-einzelpreis/) | Gutschriftposition mit negativem Preis | ❌ lehnt ab | `BR-27` |
| [C08](faelle/c08-cii-summe-falsch/) | Bruttosumme falsch (CII) | ❌ lehnt ab | `BR-CO-15`, `BR-CO-16` |

### D: Falsche Codes und Sonderfälle

| Fall | Fehler | Prüfer | Meldungen |
|---|---|---|---|
| [D01](faelle/d01-land-ausgeschrieben/) | Land als „Deutschland“ | ❌ lehnt ab | `BR-CL-14` |
| [D02](faelle/d02-ustid-ohne-de/) | USt-IdNr. ohne „DE“ | ❌ lehnt ab | `BR-CO-09` |
| [D03](faelle/d03-kleinunternehmer-ohne-grund/) | Kleinunternehmer ohne Hinweis | ❌ lehnt ab | `BR-E-10` |
| [D04](faelle/d04-skonto-als-freitext/) | Skonto falsch notiert | ❌ lehnt ab | `BR-DE-18` |
| [D05](faelle/d05-lastschrift-ohne-mandat/) | Lastschrift ohne Mandatsreferenz | ❌ lehnt ab | `PEPPOL-EN16931-R061` |
| [D06](faelle/d06-zeitraum-verdreht/) | Leistungszeitraum endet vor dem Beginn | ❌ lehnt ab | `BR-29` |
| [D07](faelle/d07-unbekannte-waehrung/) | Währung „Euro“ statt „EUR“ | ❌ lehnt ab | `BR-CL-04`, `BR-CO-15` |

### E: Prüfer sagt Ja, Rechnung ist trotzdem falsch

| Fall | Fehler | Prüfer | Meldungen |
|---|---|---|---|
| [E01](faelle/e01-iban-zahlendreher/) | IBAN mit Zahlendreher | ⚠️ nimmt an | `BR-DE-19` |
| [E02](faelle/e02-leistungsdatum-fehlt/) | Leistungsdatum fehlt | ⚠️ nimmt an | `BR-DE-TMP-32` |
| [E03](faelle/e03-menge-mal-preis/) | Menge mal Preis ergibt etwas anderes | ⚠️ nimmt an | `PEPPOL-EN16931-R120` |
| [E04](faelle/e04-leistung-diverses/) | Leistung heißt nur „Diverses“ | ⚠️ nimmt an | keine |
| [E05](faelle/e05-faellig-vor-rechnungsdatum/) | Fällig vor dem Rechnungsdatum | ⚠️ nimmt an | keine |
| [E06](faelle/e06-datum-in-ferner-zukunft/) | Rechnungsdatum im Jahr 2072 | ⚠️ nimmt an | keine |
| [E07](faelle/e07-hinweis-widerspricht/) | Hinweistext widerspricht den Daten | ⚠️ nimmt an | keine |
| [E08](faelle/e08-korrektur-ohne-bezug/) | Korrekturrechnung ohne Bezug | ⚠️ nimmt an | `BR-DE-26` |
| [E09](faelle/e09-kleinunternehmer-mit-steuer/) | § 19 im Text, Umsatzsteuer in den Daten | ⚠️ nimmt an | keine |
| [E10](faelle/e10-einheit-stueck/) | Einheit „Stk“ statt Code | ⚠️ nimmt an | `BR-CL-23` |

### F: ZUGFeRD-PDF

| Fall | Fehler | Prüfer | Meldungen |
|---|---|---|---|
| [F01](faelle/f01-pdf-ohne-xml/) | Normales PDF statt E-Rechnung | ❌ lehnt ab | ungültig (Mustang) |
| [F02](faelle/f02-falscher-dateiname/) | XML unter falschem Namen eingebettet | ❌ lehnt ab | ungültig (Mustang) |
| [F03](faelle/f03-xml-abgeschnitten/) | Eingebettetes XML ist beschädigt | ❌ lehnt ab | ungültig (Mustang) |
| [F04](faelle/f04-bild-und-daten-verschieden/) | PDF zeigt 1.190 €, die Daten sagen 1.785 € | ⚠️ nimmt an | keine |
| [F05](faelle/f05-profil-minimum/) | ZUGFeRD im Profil MINIMUM | ⚠️ nimmt an | keine |

<!-- /faelle -->

## Spiel: Schlägst du die KI?

In [`spiel/index.html`](spiel/index.html) steckt ein Suchspiel mit zehn dieser Rechnungen. Einfach herunterladen und im Browser öffnen. Der offizielle Prüfer beurteilt fünf von zehn richtig, die KI alle zehn. [So wurde getestet](KI-TEST.md).

## Selbst nachprüfen

```bash
python3 scripts/pruefen.py
```

Das Skript lädt beide Prüfprogramme, prüft alle Dateien und vergleicht mit `faelle.json`. Es braucht nur Python und Java. Bei jeder Änderung läuft es auch hier auf GitHub.

## Gut zu wissen

- Alle Firmen, Personen, Nummern und Konten sind erfunden.
- Jede korrigierte XML-Fassung besteht die Prüfung ohne eine einzige Meldung.
- Die Hinweise zu Gesetzen erklären die Testfälle. Sie sind keine Steuerberatung.
- Dies ist kein offizielles Projekt der KoSIT oder des FeRD.

## Mitmachen

Dir ist im Alltag eine andere kaputte Rechnung begegnet? [So reichst du sie ein](CONTRIBUTING.md), bitte ohne echte Daten.

## Lizenz

[MIT](LICENSE). Du darfst alles frei verwenden, auch in kommerzieller Software.

Gebaut von [taxtello](https://taxtello.de), Buchhaltung für Solo-Selbstständige. Einzelne Rechnungen kannst du dort [im Browser prüfen](https://taxtello.de/e-rechnung-pruefen), ohne sie hochzuladen.
