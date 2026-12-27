# D02: USt-IdNr. ohne „DE“

*VAT ID without country prefix*

**Was ist kaputt?** Als USt-IdNr. steht nur `123456789` da.

**Warum ist das ein Problem?** Ohne Länderkürzel ist es keine gültige USt-IdNr. Häufig landet hier versehentlich die Steuernummer.

**So geht es richtig:** USt-IdNr. mit `DE` ausgeben. Eine Steuernummer gehört in BT-32 mit dem Steuerschema `FC`.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-CO-09`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -24,3 +24,3 @@
       <cac:PartyTaxScheme>
-        <cbc:CompanyID>123456789</cbc:CompanyID>
+        <cbc:CompanyID>DE123456789</cbc:CompanyID>
         <cac:TaxScheme>
```

[Alle Fälle](../../README.md)
