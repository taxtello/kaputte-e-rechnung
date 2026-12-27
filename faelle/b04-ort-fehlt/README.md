# B04: Ort des Kunden fehlt

*Buyer city missing*

**Was ist kaputt?** In der Adresse des Kunden fehlt der Ort.

**Warum ist das ein Problem?** Die XRechnung verlangt Ort und Postleitzahl. Das passiert leicht, wenn beides in einem Feld gespeichert ist.

**So geht es richtig:** Postleitzahl und Ort getrennt speichern und getrennt ausgeben.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DE-8`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -44,2 +44,3 @@
         <cbc:StreetName>Beispielallee 2</cbc:StreetName>
+        <cbc:CityName>Beispielhausen</cbc:CityName>
         <cbc:PostalZone>54321</cbc:PostalZone>
```

[Alle Fälle](../../README.md)
