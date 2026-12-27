# A04: Betrag mit deutschem Komma

*Decimal comma instead of a decimal point*

**Was ist kaputt?** Der Zahlbetrag steht als `1190,00` in der Datei.

**Warum ist das ein Problem?** XML-Zahlen brauchen einen Punkt. Der Betrag ist damit gar keine Zahl.

**So geht es richtig:** Beträge unabhängig von der Spracheinstellung mit Punkt und ohne Tausendertrennzeichen schreiben: `1190.00`.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: Schemafehler

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -82,3 +82,3 @@
     <cbc:TaxInclusiveAmount currencyID="EUR">1190.00</cbc:TaxInclusiveAmount>
-    <cbc:PayableAmount currencyID="EUR">1190,00</cbc:PayableAmount>
+    <cbc:PayableAmount currencyID="EUR">1190.00</cbc:PayableAmount>
   </cac:LegalMonetaryTotal>
```

[Alle Fälle](../../README.md)
