# B06: Rechnungsnummer ist leer

*Empty invoice number*

**Was ist kaputt?** Das Element `ID` ist vorhanden, enthält aber nichts.

**Warum ist das ein Problem?** Ein leeres Element zählt nicht als Angabe. Oft wurde ein Entwurf ohne Nummer exportiert.

**So geht es richtig:** Rechnung erst exportieren, wenn die Nummer vergeben ist. Leere Elemente ganz weglassen.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-02`, `PEPPOL-EN16931-R008`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -6,3 +6,3 @@
   <cbc:ProfileID>urn:fdc:peppol.eu:2017:poacc:billing:01:1.0</cbc:ProfileID>
-  <cbc:ID></cbc:ID>
+  <cbc:ID>RE-2027-001</cbc:ID>
   <cbc:IssueDate>2027-01-04</cbc:IssueDate>
```

[Alle Fälle](../../README.md)
