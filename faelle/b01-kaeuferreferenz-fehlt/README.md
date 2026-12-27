# B01: Käuferreferenz fehlt

*Buyer reference missing*

**Was ist kaputt?** Das Feld BT-10 (`BuyerReference`) ist nicht da.

**Warum ist das ein Problem?** Die XRechnung verlangt es immer. Bei Behörden steht hier die Leitweg-ID, bei Firmen eine Referenz des Kunden.

**So geht es richtig:** Leitweg-ID oder Referenz beim Kunden erfragen und in BT-10 eintragen.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DE-15`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -11,2 +11,3 @@
   <cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
+  <cbc:BuyerReference>Projekt Website</cbc:BuyerReference>
   <cac:AccountingSupplierParty>
```

[Alle Fälle](../../README.md)
