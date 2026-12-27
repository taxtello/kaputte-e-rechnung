# D07: Währung „Euro“ statt „EUR“

*Currency name instead of ISO code*

**Was ist kaputt?** Als Rechnungswährung steht `Euro` in der Datei.

**Warum ist das ein Problem?** Erlaubt sind nur dreistellige ISO-Codes.

**So geht es richtig:** `EUR` ausgeben, im Kopf und an jedem Betrag.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-CL-04`, `BR-CO-15`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -10,3 +10,3 @@
   <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>
-  <cbc:DocumentCurrencyCode>Euro</cbc:DocumentCurrencyCode>
+  <cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
   <cbc:BuyerReference>Projekt Website</cbc:BuyerReference>
```

[Alle Fälle](../../README.md)
