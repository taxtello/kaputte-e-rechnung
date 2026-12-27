# E09: § 19 im Text, Umsatzsteuer in den Daten

*Small-business note but VAT charged*

**Was ist kaputt?** Im Hinweis steht, dass nach § 19 UStG keine Umsatzsteuer berechnet wird. Die Daten weisen trotzdem 190,00 € aus.

**Warum ist das ein Problem?** Für den Prüfer ist Freitext nur Text. Steuerlich ist das heikel, denn unberechtigt ausgewiesene Umsatzsteuer kann geschuldet werden.

**So geht es richtig:** Steuerkategorie `E` mit 0 % und Befreiungsgrund verwenden, siehe `d03`. Im Zweifel steuerlich beraten lassen.

**Offizieller Prüfer:** nimmt die Rechnung an ⚠️ · Meldungen: keine

**Quelle:** [§ 14c UStG](https://www.gesetze-im-internet.de/ustg_1980/__14c.html)

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -10,3 +10,2 @@
   <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>
-  <cbc:Note>Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.</cbc:Note>
   <cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
@@ -66,9 +65,10 @@
   <cac:TaxTotal>
-    <cbc:TaxAmount currencyID="EUR">190.00</cbc:TaxAmount>
+    <cbc:TaxAmount currencyID="EUR">0.00</cbc:TaxAmount>
     <cac:TaxSubtotal>
       <cbc:TaxableAmount currencyID="EUR">1000.00</cbc:TaxableAmount>
-      <cbc:TaxAmount currencyID="EUR">190.00</cbc:TaxAmount>
+      <cbc:TaxAmount currencyID="EUR">0.00</cbc:TaxAmount>
       <cac:TaxCategory>
-        <cbc:ID>S</cbc:ID>
-        <cbc:Percent>19</cbc:Percent>
+        <cbc:ID>E</cbc:ID>
+        <cbc:Percent>0</cbc:Percent>
+        <cbc:TaxExemptionReason>Kein Ausweis von Umsatzsteuer, Kleinunternehmer gemäß § 19 UStG</cbc:TaxExemptionReason>
         <cac:TaxScheme>
@@ -82,4 +82,4 @@
     <cbc:TaxExclusiveAmount currencyID="EUR">1000.00</cbc:TaxExclusiveAmount>
-    <cbc:TaxInclusiveAmount currencyID="EUR">1190.00</cbc:TaxInclusiveAmount>
-    <cbc:PayableAmount currencyID="EUR">1190.00</cbc:PayableAmount>
+    <cbc:TaxInclusiveAmount currencyID="EUR">1000.00</cbc:TaxInclusiveAmount>
+    <cbc:PayableAmount currencyID="EUR">1000.00</cbc:PayableAmount>
   </cac:LegalMonetaryTotal>
@@ -92,4 +92,4 @@
       <cac:ClassifiedTaxCategory>
-        <cbc:ID>S</cbc:ID>
-        <cbc:Percent>19</cbc:Percent>
+        <cbc:ID>E</cbc:ID>
+        <cbc:Percent>0</cbc:Percent>
         <cac:TaxScheme>
@@ -110,4 +110,4 @@
       <cac:ClassifiedTaxCategory>
-        <cbc:ID>S</cbc:ID>
-        <cbc:Percent>19</cbc:Percent>
+        <cbc:ID>E</cbc:ID>
+        <cbc:Percent>0</cbc:Percent>
         <cac:TaxScheme>
```

[Alle Fälle](../../README.md)
