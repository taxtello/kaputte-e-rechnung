# C02: Positionen passen nicht zur Summe

*Line totals do not add up*

**Was ist kaputt?** Die Positionen ergeben 1000,00 €, als Summe steht 1050,00 € da.

**Warum ist das ein Problem?** Meist wurde eine Position gelöscht, aber die Summe nicht neu berechnet.

**So geht es richtig:** Summen immer aus den Positionen berechnen und nie getrennt speichern.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-CO-10`, `BR-CO-13`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -79,3 +79,3 @@
   <cac:LegalMonetaryTotal>
-    <cbc:LineExtensionAmount currencyID="EUR">1050.00</cbc:LineExtensionAmount>
+    <cbc:LineExtensionAmount currencyID="EUR">1000.00</cbc:LineExtensionAmount>
     <cbc:TaxExclusiveAmount currencyID="EUR">1000.00</cbc:TaxExclusiveAmount>
```

[Alle Fälle](../../README.md)
