# E06: Rechnungsdatum im Jahr 2072

*Issue date in the year 2072*

**Was ist kaputt?** Das Rechnungsdatum lautet 2072-01-04, die Ziffern sind vertauscht.

**Warum ist das ein Problem?** Das Format stimmt, also hat der Prüfer nichts einzuwenden.

**So geht es richtig:** Beim Empfang warnen, wenn ein Datum weit in der Zukunft oder Vergangenheit liegt.

**Offizieller Prüfer:** nimmt die Rechnung an ⚠️ · Meldungen: keine

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -7,3 +7,3 @@
   <cbc:ID>RE-2027-001</cbc:ID>
-  <cbc:IssueDate>2072-01-04</cbc:IssueDate>
+  <cbc:IssueDate>2027-01-04</cbc:IssueDate>
   <cbc:DueDate>2027-01-18</cbc:DueDate>
```

[Alle Fälle](../../README.md)
