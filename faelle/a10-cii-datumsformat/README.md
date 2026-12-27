# A10: CII-Datum mit Bindestrichen

*CII date with hyphens*

**Was ist kaputt?** In der CII-Fassung steht `2027-01-04`, obwohl das Format 102 `JJJJMMTT` bedeutet.

**Warum ist das ein Problem?** UBL und CII schreiben Datumsangaben verschieden. Wer beide erzeugt, verwechselt sie leicht.

**So geht es richtig:** In CII mit `format="102"` ohne Bindestriche schreiben: `20270104`.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `CII-DT-097`, `BR-TMP-7`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -16,3 +16,3 @@
     <ram:IssueDateTime>
-      <udt:DateTimeString format="102">2027-01-04</udt:DateTimeString>
+      <udt:DateTimeString format="102">20270104</udt:DateTimeString>
     </ram:IssueDateTime>
```

[Alle Fälle](../../README.md)
