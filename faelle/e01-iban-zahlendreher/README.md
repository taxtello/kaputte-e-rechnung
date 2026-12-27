# E01: IBAN mit Zahlendreher

*IBAN with swapped digits*

**Was ist kaputt?** Zwei Ziffern der IBAN sind vertauscht, die Prüfsumme stimmt nicht mehr.

**Warum ist das ein Problem?** Der offizielle Prüfer meldet nur eine Warnung und nimmt die Rechnung an. Wer Warnungen ausblendet, merkt es erst beim Bezahlen.

**So geht es richtig:** IBAN-Prüfsumme (Modulo 97) schon bei der Eingabe prüfen und Warnungen anzeigen.

**Offizieller Prüfer:** nimmt die Rechnung an ⚠️ · Meldungen: `BR-DE-19`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -61,3 +61,3 @@
     <cac:PayeeFinancialAccount>
-      <cbc:ID>DE79000000001234567809</cbc:ID>
+      <cbc:ID>DE79000000001234567890</cbc:ID>
     </cac:PayeeFinancialAccount>
```

[Alle Fälle](../../README.md)
