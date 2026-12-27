# A06: Richtige Felder, falsche Reihenfolge

*Valid elements in the wrong order*

**Was ist kaputt?** Die Rechnungsart steht vor der Rechnungsnummer.

**Warum ist das ein Problem?** In UBL ist die Reihenfolge der Elemente fest vorgeschrieben. Die Datei sieht vollständig aus und fällt trotzdem durch.

**So geht es richtig:** Elemente in der Reihenfolge des Schemas ausgeben.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: Schemafehler

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -6,3 +6,2 @@
   <cbc:ProfileID>urn:fdc:peppol.eu:2017:poacc:billing:01:1.0</cbc:ProfileID>
-  <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>
   <cbc:ID>RE-2027-001</cbc:ID>
@@ -10,2 +9,3 @@
   <cbc:DueDate>2027-01-18</cbc:DueDate>
+  <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>
   <cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
```

[Alle Fälle](../../README.md)
