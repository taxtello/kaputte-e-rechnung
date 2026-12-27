# D03: Kleinunternehmer ohne Hinweis

*VAT exemption without a reason*

**Was ist kaputt?** Die Rechnung weist keine Umsatzsteuer aus, sagt aber nicht warum.

**Warum ist das ein Problem?** Bei Steuerkategorie `E` verlangt die Norm einen Befreiungsgrund.

**So geht es richtig:** Grund in BT-120 angeben, zum Beispiel den Hinweis auf § 19 UStG.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-E-10`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -72,2 +72,3 @@
         <cbc:Percent>0</cbc:Percent>
+        <cbc:TaxExemptionReason>Kein Ausweis von Umsatzsteuer, Kleinunternehmer gemäß § 19 UStG</cbc:TaxExemptionReason>
         <cac:TaxScheme>
```

[Alle Fälle](../../README.md)
