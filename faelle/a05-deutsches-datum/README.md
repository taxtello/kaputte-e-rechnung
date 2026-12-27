# A05: Datum als TT.MM.JJJJ

*German date format*

**Was ist kaputt?** Das Rechnungsdatum steht als `04.01.2027` in der Datei.

**Warum ist das ein Problem?** Das Schema verlangt JJJJ-MM-TT. So lässt sich das Datum nicht einlesen.

**So geht es richtig:** Datum als `2027-01-04` ausgeben.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: Schemafehler

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -7,3 +7,3 @@
   <cbc:ID>RE-2027-001</cbc:ID>
-  <cbc:IssueDate>04.01.2027</cbc:IssueDate>
+  <cbc:IssueDate>2027-01-04</cbc:IssueDate>
   <cbc:DueDate>2027-01-18</cbc:DueDate>
```

[Alle Fälle](../../README.md)
