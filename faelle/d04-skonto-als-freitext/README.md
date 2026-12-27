# D04: Skonto falsch notiert

*Malformed cash discount line*

**Was ist kaputt?** In den Zahlungsbedingungen steht `#SKONTO#TAGE=7#PROZENT=2#`.

**Warum ist das ein Problem?** Die XRechnung hat für Skonto eine feste Schreibweise mit zwei Nachkommastellen. Zeilen, die mit `#` beginnen, werden streng geprüft.

**So geht es richtig:** So schreiben: `#SKONTO#TAGE=7#PROZENT=2.00#`, gefolgt von einem Zeilenumbruch.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DE-18`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -65,3 +65,3 @@
   <cac:PaymentTerms>
-    <cbc:Note>#SKONTO#TAGE=7#PROZENT=2#
+    <cbc:Note>#SKONTO#TAGE=7#PROZENT=2.00#
 </cbc:Note>
```

[Alle Fälle](../../README.md)
