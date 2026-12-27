# B07: Überweisung ohne Konto

*Credit transfer without an account*

**Was ist kaputt?** Als Zahlungsart steht SEPA-Überweisung, aber es gibt keine Bankverbindung.

**Warum ist das ein Problem?** Der Kunde weiß nicht, wohin er zahlen soll.

**So geht es richtig:** Bei Code 58 oder 30 immer die Gruppe BG-17 mit IBAN ausgeben.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DE-23-a`, `BR-61`, `BR-DE-19`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -60,2 +60,5 @@
     <cbc:PaymentMeansCode>58</cbc:PaymentMeansCode>
+    <cac:PayeeFinancialAccount>
+      <cbc:ID>DE79000000001234567890</cbc:ID>
+    </cac:PayeeFinancialAccount>
   </cac:PaymentMeans>
```

[Alle Fälle](../../README.md)
