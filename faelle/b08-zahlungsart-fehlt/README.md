# B08: Keine Zahlungsangaben

*Payment instructions missing*

**Was ist kaputt?** Der ganze Block mit Zahlungsart und Konto fehlt.

**Warum ist das ein Problem?** Die EU-Norm erlaubt das, die XRechnung nicht.

**So geht es richtig:** Gruppe BG-16 mit Zahlungsart ausgeben, bei Überweisung mit IBAN.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DE-1`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -58,2 +58,8 @@
   </cac:Delivery>
+  <cac:PaymentMeans>
+    <cbc:PaymentMeansCode>58</cbc:PaymentMeansCode>
+    <cac:PayeeFinancialAccount>
+      <cbc:ID>DE79000000001234567890</cbc:ID>
+    </cac:PayeeFinancialAccount>
+  </cac:PaymentMeans>
   <cac:TaxTotal>
```

[Alle Fälle](../../README.md)
