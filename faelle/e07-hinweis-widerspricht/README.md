# E07: Hinweistext widerspricht den Daten

*Free-text note contradicts the data*

**Was ist kaputt?** Im Freitext steht eine andere IBAN und ein anderer Betrag als in den Datenfeldern.

**Warum ist das ein Problem?** Menschen lesen den Text, Programme die Felder. Beide überweisen dann etwas anderes. Auch Betrüger nutzen so etwas.

**So geht es richtig:** Keine Zahlungsdaten im Freitext wiederholen. Beim Empfang bei abweichender Bankverbindung nachfragen.

**Offizieller Prüfer:** nimmt die Rechnung an ⚠️ · Meldungen: keine

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -10,3 +10,2 @@
   <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>
-  <cbc:Note>Bitte überweisen Sie 1.290,00 EUR auf unser neues Konto DE02000000000987654321.</cbc:Note>
   <cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
```

[Alle Fälle](../../README.md)
