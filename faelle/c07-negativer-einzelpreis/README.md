# C07: Gutschriftposition mit negativem Preis

*Negative item price*

**Was ist kaputt?** Eine Position zieht 50,00 € ab, indem der Einzelpreis negativ ist.

**Warum ist das ein Problem?** Einzelpreise dürfen nie negativ sein. Der Abzug gehört in die Menge.

**So geht es richtig:** Menge auf −1 setzen und den Einzelpreis positiv lassen.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-27`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -104,3 +104,3 @@
     <cbc:ID>2</cbc:ID>
-    <cbc:InvoicedQuantity unitCode="C62">1</cbc:InvoicedQuantity>
+    <cbc:InvoicedQuantity unitCode="C62">-1</cbc:InvoicedQuantity>
     <cbc:LineExtensionAmount currencyID="EUR">-50.00</cbc:LineExtensionAmount>
@@ -117,3 +117,3 @@
     <cac:Price>
-      <cbc:PriceAmount currencyID="EUR">-50.00</cbc:PriceAmount>
+      <cbc:PriceAmount currencyID="EUR">50.00</cbc:PriceAmount>
     </cac:Price>
```

[Alle Fälle](../../README.md)
