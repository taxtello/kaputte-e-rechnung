# C04: Drei Nachkommastellen in der Summe

*Three decimal places in a total*

**Was ist kaputt?** Der Nettobetrag der Position steht als `950.001` da.

**Warum ist das ein Problem?** Summen dürfen höchstens zwei Nachkommastellen haben. Nur Einzelpreise dürfen genauer sein.

**So geht es richtig:** Positionssummen auf zwei Stellen runden, bevor sie addiert werden.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DEC-23`, `UBL-DT-01`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -87,3 +87,3 @@
     <cbc:InvoicedQuantity unitCode="HUR">10</cbc:InvoicedQuantity>
-    <cbc:LineExtensionAmount currencyID="EUR">950.001</cbc:LineExtensionAmount>
+    <cbc:LineExtensionAmount currencyID="EUR">950.00</cbc:LineExtensionAmount>
     <cac:Item>
```

[Alle Fälle](../../README.md)
