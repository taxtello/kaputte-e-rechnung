# C05: Anzahlung nicht abgezogen

*Prepaid amount not deducted*

**Was ist kaputt?** Es sind 200,00 € als bezahlt angegeben, gefordert wird aber weiter der volle Betrag.

**Warum ist das ein Problem?** Der Kunde zahlt sonst doppelt.

**So geht es richtig:** Zahlbetrag = Bruttosumme − bereits gezahlter Betrag.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-CO-16`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -83,3 +83,3 @@
     <cbc:PrepaidAmount currencyID="EUR">200.00</cbc:PrepaidAmount>
-    <cbc:PayableAmount currencyID="EUR">1190.00</cbc:PayableAmount>
+    <cbc:PayableAmount currencyID="EUR">990.00</cbc:PayableAmount>
   </cac:LegalMonetaryTotal>
```

[Alle Fälle](../../README.md)
