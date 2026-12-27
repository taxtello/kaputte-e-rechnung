# C06: Rabatt steht da, zählt aber nicht

*Allowance missing from the totals*

**Was ist kaputt?** Ein Rabatt von 100,00 € ist aufgeführt, in den Summen fehlt er.

**Warum ist das ein Problem?** Die Beschreibung verspricht einen Rabatt, den der Kunde nicht bekommt.

**So geht es richtig:** Rabatte auf Belegebene in `AllowanceTotalAmount`, Nettosumme und Steuerbasis berücksichtigen.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-CO-11`, `BR-S-08`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -77,6 +77,6 @@
   <cac:TaxTotal>
-    <cbc:TaxAmount currencyID="EUR">190.00</cbc:TaxAmount>
+    <cbc:TaxAmount currencyID="EUR">171.00</cbc:TaxAmount>
     <cac:TaxSubtotal>
-      <cbc:TaxableAmount currencyID="EUR">1000.00</cbc:TaxableAmount>
-      <cbc:TaxAmount currencyID="EUR">190.00</cbc:TaxAmount>
+      <cbc:TaxableAmount currencyID="EUR">900.00</cbc:TaxableAmount>
+      <cbc:TaxAmount currencyID="EUR">171.00</cbc:TaxAmount>
       <cac:TaxCategory>
@@ -92,5 +92,6 @@
     <cbc:LineExtensionAmount currencyID="EUR">1000.00</cbc:LineExtensionAmount>
-    <cbc:TaxExclusiveAmount currencyID="EUR">1000.00</cbc:TaxExclusiveAmount>
-    <cbc:TaxInclusiveAmount currencyID="EUR">1190.00</cbc:TaxInclusiveAmount>
-    <cbc:PayableAmount currencyID="EUR">1190.00</cbc:PayableAmount>
+    <cbc:TaxExclusiveAmount currencyID="EUR">900.00</cbc:TaxExclusiveAmount>
+    <cbc:TaxInclusiveAmount currencyID="EUR">1071.00</cbc:TaxInclusiveAmount>
+    <cbc:AllowanceTotalAmount currencyID="EUR">100.00</cbc:AllowanceTotalAmount>
+    <cbc:PayableAmount currencyID="EUR">1071.00</cbc:PayableAmount>
   </cac:LegalMonetaryTotal>
```

[Alle Fälle](../../README.md)
