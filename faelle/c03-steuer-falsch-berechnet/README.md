# C03: 19 % angegeben, 16 % gerechnet

*VAT amount does not match the rate*

**Was ist kaputt?** Als Steuersatz steht 19 %, der Steuerbetrag entspricht aber 16 %.

**Warum ist das ein Problem?** Der Fehler ist in sich schlüssig: Alle Summen passen zum falschen Steuerbetrag. Nur der Vergleich mit dem Satz deckt ihn auf.

**So geht es richtig:** Steuerbetrag je Steuersatz aus Nettosumme mal Satz berechnen und auf zwei Stellen runden.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-CO-17`, `BR-S-09`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -65,6 +65,6 @@
   <cac:TaxTotal>
-    <cbc:TaxAmount currencyID="EUR">160.00</cbc:TaxAmount>
+    <cbc:TaxAmount currencyID="EUR">190.00</cbc:TaxAmount>
     <cac:TaxSubtotal>
       <cbc:TaxableAmount currencyID="EUR">1000.00</cbc:TaxableAmount>
-      <cbc:TaxAmount currencyID="EUR">160.00</cbc:TaxAmount>
+      <cbc:TaxAmount currencyID="EUR">190.00</cbc:TaxAmount>
       <cac:TaxCategory>
@@ -81,4 +81,4 @@
     <cbc:TaxExclusiveAmount currencyID="EUR">1000.00</cbc:TaxExclusiveAmount>
-    <cbc:TaxInclusiveAmount currencyID="EUR">1160.00</cbc:TaxInclusiveAmount>
-    <cbc:PayableAmount currencyID="EUR">1160.00</cbc:PayableAmount>
+    <cbc:TaxInclusiveAmount currencyID="EUR">1190.00</cbc:TaxInclusiveAmount>
+    <cbc:PayableAmount currencyID="EUR">1190.00</cbc:PayableAmount>
   </cac:LegalMonetaryTotal>
```

[Alle Fälle](../../README.md)
