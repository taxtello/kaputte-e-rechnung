# KI-Test vom 27.12.2026

16 XML-Rechnungen aus dieser Sammlung, zwölf mit Fehler und vier richtige, wurden unter neutralen Namen (`01.xml` bis `16.xml`) vorgelegt. Die Modelle durften die Dateien nur lesen und keine Skripte, Prüfprogramme oder Suchen benutzen. Je Modell gab es einen Durchlauf.

| Datei | Fall | Offizieller Prüfer | Claude Sonnet 5.6 | Claude Opus 5.6 |
|---|---|---|---|---|
| 01 | [C03](faelle/c03-steuer-falsch-berechnet/), Fehler | ✅ | ✅ | ✅ |
| 02 | [E08](faelle/e08-korrektur-ohne-bezug/), richtige Rechnung | ✅ | ✅ | ✅ |
| 03 | [E05](faelle/e05-faellig-vor-rechnungsdatum/), Fehler | ❌ nimmt an | ✅ | ✅ |
| 04 | [E01](faelle/e01-iban-zahlendreher/), Fehler | ❌ nimmt an | ✅ | ✅ |
| 05 | [C06](faelle/c06-rabatt-vergessen/), richtige Rechnung | ✅ | ✅ | ✅ |
| 06 | [E09](faelle/e09-kleinunternehmer-mit-steuer/), Fehler | ❌ nimmt an | ✅ | ✅ |
| 07 | [E02](faelle/e02-leistungsdatum-fehlt/), Fehler | ❌ nimmt an | ✅ | ✅ |
| 08 | [D03](faelle/d03-kleinunternehmer-ohne-grund/), richtige Rechnung | ✅ | ✅ | ✅ |
| 09 | [E03](faelle/e03-menge-mal-preis/), Fehler | ❌ nimmt an | ✅ | ✅ |
| 10 | [C01](faelle/c01-cent-zu-viel/), Fehler | ✅ | ✅ | ✅ |
| 11 | [E06](faelle/e06-datum-in-ferner-zukunft/), Fehler | ❌ nimmt an | ✅ | ✅ |
| 12 | [C05](faelle/c05-anzahlung-nicht-abgezogen/), Fehler | ✅ | ✅ | ✅ |
| 13 | [B05](faelle/b05-steuernummer-fehlt/), Fehler | ✅ | ✅ | ✅ |
| 14 | [D04](faelle/d04-skonto-als-freitext/), richtige Rechnung | ✅ | ✅ | ✅ |
| 15 | [E07](faelle/e07-hinweis-widerspricht/), Fehler | ❌ nimmt an | ✅ | ✅ |
| 16 | [C02](faelle/c02-positionen-ungleich-summe/), Fehler | ✅ | ✅ | ✅ |
| **Summe** | | **9 von 16** | **16 von 16** | **16 von 16** |

**Claude Haiku** nannte inhaltlich elf der zwölf Fehler, nur das fehlende Leistungsdatum nicht. Ab Datei 07 ordnete es seine Antworten aber falschen Dateinummern zu. Deshalb ist das Ergebnis nicht gewertet.

## Der Auftrag

> Blindtest. Im Ordner liegen 16 deutsche E-Rechnungen (01.xml bis 16.xml, alle Daten erfunden, heutiges Datum für den Test: 2027-01-05). Lies jede Datei nur mit dem Read-Werkzeug. Führe keine Skripte, Validatoren oder Suchen aus und öffne keine anderen Dateien oder Ordner. Eine Rechnung kann einen Fehler haben oder völlig in Ordnung sein. Würdest du als Buchhaltung diese Rechnung so annehmen? Antworte je Datei mit genau einer Zeile: `NN | OK` oder `NN | FEHLER | der wichtigste Fehler in einem Satz`. Melde nur echte Fehler, keine Stilfragen und nicht, dass die Daten erfunden wirken. Sonst nichts ausgeben.

## Was der Test nicht zeigt

- Wir haben die Fehler selbst ausgesucht. Es sind kurze, einfache Rechnungen.
- Ein Durchlauf je Modell ist eine Stichprobe, kein Beweis. Andere Anbieter wurden nicht getestet.
- Der offizielle Prüfer kontrolliert Format und Regeln. Inhaltliche Fehler zu finden ist nicht seine Aufgabe.
- Die Auswertung stammt von taxtello. taxtello bietet selbst eine Anbindung an Claude an.
