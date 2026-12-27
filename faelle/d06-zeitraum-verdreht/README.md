# D06: Leistungszeitraum endet vor dem Beginn

*Billing period ends before it starts*

**Was ist kaputt?** Der Zeitraum läuft vom 31. Januar bis zum 1. Januar 2027.

**Warum ist das ein Problem?** Meist sind zwei Felder vertauscht.

**So geht es richtig:** Schon bei der Eingabe prüfen, dass das Ende nicht vor dem Beginn liegt.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-29`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -13,4 +13,4 @@
   <cac:InvoicePeriod>
-    <cbc:StartDate>2027-01-31</cbc:StartDate>
-    <cbc:EndDate>2027-01-01</cbc:EndDate>
+    <cbc:StartDate>2027-01-01</cbc:StartDate>
+    <cbc:EndDate>2027-01-31</cbc:EndDate>
   </cac:InvoicePeriod>
```

[Alle Fälle](../../README.md)
