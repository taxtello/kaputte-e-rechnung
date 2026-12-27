# E05: Fällig vor dem Rechnungsdatum

*Due date before the issue date*

**Was ist kaputt?** Die Rechnung ist vom 4. Januar 2027 und war am 18. Januar 2026 fällig.

**Warum ist das ein Problem?** Typischer Fehler am Jahreswechsel. Mahnläufe können die Rechnung sofort als überfällig behandeln.

**So geht es richtig:** Fälligkeit aus Rechnungsdatum und Zahlungsziel berechnen, nicht eintippen.

**Offizieller Prüfer:** nimmt die Rechnung an ⚠️ · Meldungen: keine

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -8,3 +8,3 @@
   <cbc:IssueDate>2027-01-04</cbc:IssueDate>
-  <cbc:DueDate>2026-01-18</cbc:DueDate>
+  <cbc:DueDate>2027-01-18</cbc:DueDate>
   <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>
```

[Alle Fälle](../../README.md)
