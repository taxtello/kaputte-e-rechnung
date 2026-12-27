# D05: Lastschrift ohne Mandatsreferenz

*Direct debit without a mandate reference*

**Was ist kaputt?** Als Zahlungsart steht SEPA-Lastschrift, die Mandatsreferenz fehlt.

**Warum ist das ein Problem?** Ohne Referenz kann der Kunde die Abbuchung nicht zuordnen.

**So geht es richtig:** Bei Code 59 Mandatsreferenz, Gläubiger-ID und IBAN des Kunden angeben.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `PEPPOL-EN16931-R061`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -64,2 +64,3 @@
     <cac:PaymentMandate>
+      <cbc:ID>MANDAT-0001</cbc:ID>
       <cac:PayerFinancialAccount>
```

[Alle Fälle](../../README.md)
