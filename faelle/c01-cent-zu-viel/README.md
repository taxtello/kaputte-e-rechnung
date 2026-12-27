# C01: Ein Cent zu viel

*Off by one cent*

**Was ist kaputt?** Netto 1000,00 € und Umsatzsteuer 190,00 € ergeben laut Datei 1190,01 €.

**Warum ist das ein Problem?** Summen müssen auf den Cent stimmen. Ursache ist meist das Rechnen mit Gleitkommazahlen.

**So geht es richtig:** In ganzen Cent oder mit Dezimalzahlen rechnen und Summen aus gerundeten Werten bilden.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-CO-15`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -81,4 +81,4 @@
     <cbc:TaxExclusiveAmount currencyID="EUR">1000.00</cbc:TaxExclusiveAmount>
-    <cbc:TaxInclusiveAmount currencyID="EUR">1190.01</cbc:TaxInclusiveAmount>
-    <cbc:PayableAmount currencyID="EUR">1190.01</cbc:PayableAmount>
+    <cbc:TaxInclusiveAmount currencyID="EUR">1190.00</cbc:TaxInclusiveAmount>
+    <cbc:PayableAmount currencyID="EUR">1190.00</cbc:PayableAmount>
   </cac:LegalMonetaryTotal>
```

[Alle Fälle](../../README.md)
