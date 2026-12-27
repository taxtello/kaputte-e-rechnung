# A09: Kennung einer alten XRechnung-Version

*Outdated XRechnung specification identifier*

**Was ist kaputt?** Die Datei nennt sich XRechnung 2.3. Geprüft wird gegen Version 3.0.

**Warum ist das ein Problem?** Die Kennung entscheidet, welche Regeln gelten. Eine veraltete Kennung passt zu keinem aktuellen Szenario, auch wenn sonst alles stimmt.

**So geht es richtig:** Aktuelle Kennung verwenden: `urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0`. Danach neu prüfen, denn auch Regeln haben sich geändert.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: kein passendes Prüfszenario

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -4,3 +4,3 @@
              xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
-  <cbc:CustomizationID>urn:cen.eu:en16931:2017#compliant#urn:xoev-de:kosit:standard:xrechnung_2.3</cbc:CustomizationID>
+  <cbc:CustomizationID>urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0</cbc:CustomizationID>
   <cbc:ProfileID>urn:fdc:peppol.eu:2017:poacc:billing:01:1.0</cbc:ProfileID>
```

[Alle Fälle](../../README.md)
