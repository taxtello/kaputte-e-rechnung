# E03: Menge mal Preis ergibt etwas anderes

*Quantity times price does not match the line total*

**Was ist kaputt?** 10 Stunden zu 85,00 € sollen 950,00 € ergeben. Richtig wären 850,00 €.

**Warum ist das ein Problem?** Der Prüfer warnt nur. Die Summen danach passen zusammen, also bleibt die Rechnung gültig.

**So geht es richtig:** Positionssumme immer aus Menge und Preis berechnen und beim Empfang nachrechnen.

**Offizieller Prüfer:** nimmt die Rechnung an ⚠️ · Meldungen: `PEPPOL-EN16931-R120`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -99,3 +99,3 @@
     <cac:Price>
-      <cbc:PriceAmount currencyID="EUR">85.00</cbc:PriceAmount>
+      <cbc:PriceAmount currencyID="EUR">95.00</cbc:PriceAmount>
     </cac:Price>
```

[Alle Fälle](../../README.md)
