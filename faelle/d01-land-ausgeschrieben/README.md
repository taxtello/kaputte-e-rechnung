# D01: Land als „Deutschland“

*Country name instead of ISO code*

**Was ist kaputt?** Beim Kunden steht `Deutschland` statt `DE`.

**Warum ist das ein Problem?** Erlaubt sind nur zweistellige ISO-Codes.

**So geht es richtig:** Länder intern als ISO-3166-Code speichern.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-CL-14`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -47,3 +47,3 @@
         <cac:Country>
-          <cbc:IdentificationCode>Deutschland</cbc:IdentificationCode>
+          <cbc:IdentificationCode>DE</cbc:IdentificationCode>
         </cac:Country>
```

[Alle Fälle](../../README.md)
