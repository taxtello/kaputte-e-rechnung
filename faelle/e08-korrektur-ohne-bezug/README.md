# E08: Korrekturrechnung ohne Bezug

*Corrected invoice without a reference*

**Was ist kaputt?** Die Rechnung ist als Korrektur (Code 384) markiert, nennt aber die ursprüngliche Rechnung nicht.

**Warum ist das ein Problem?** Der Prüfer warnt nur. Der Kunde kann die Korrektur nicht zuordnen und bucht womöglich beide.

**So geht es richtig:** Nummer der ursprünglichen Rechnung in BG-3 angeben.

**Offizieller Prüfer:** nimmt die Rechnung an ⚠️ · Meldungen: `BR-DE-26`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -12,2 +12,7 @@
   <cbc:BuyerReference>Projekt Website</cbc:BuyerReference>
+  <cac:BillingReference>
+    <cac:InvoiceDocumentReference>
+      <cbc:ID>RE-2026-099</cbc:ID>
+    </cac:InvoiceDocumentReference>
+  </cac:BillingReference>
   <cac:AccountingSupplierParty>
```

[Alle Fälle](../../README.md)
