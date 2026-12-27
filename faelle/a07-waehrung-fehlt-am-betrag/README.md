# A07: Betrag ohne Währungsangabe

*Amount without currencyID*

**Was ist kaputt?** Am Zahlbetrag fehlt das Attribut `currencyID`.

**Warum ist das ein Problem?** Jeder Betrag in UBL muss seine Währung selbst nennen. Die Währung im Kopf reicht nicht.

**So geht es richtig:** `currencyID="EUR"` an jedem Betrag ausgeben.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: Schemafehler

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -82,3 +82,3 @@
     <cbc:TaxInclusiveAmount currencyID="EUR">1190.00</cbc:TaxInclusiveAmount>
-    <cbc:PayableAmount>1190.00</cbc:PayableAmount>
+    <cbc:PayableAmount currencyID="EUR">1190.00</cbc:PayableAmount>
   </cac:LegalMonetaryTotal>
```

[Alle Fälle](../../README.md)
