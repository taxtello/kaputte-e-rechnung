# B09: Elektronische Adresse des Kunden fehlt

*Buyer electronic address missing*

**Was ist kaputt?** Die elektronische Adresse BT-49 (`EndpointID`) fehlt beim Kunden.

**Warum ist das ein Problem?** Sie ist nicht dasselbe wie die E-Mail im Kontakt. Ältere Software kennt das Feld oft nicht.

**So geht es richtig:** Für E-Mail `schemeID="EM"` verwenden, für die USt-IdNr. `9930`, für die Leitweg-ID `0204`.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `PEPPOL-EN16931-R010`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -41,2 +41,3 @@
     <cac:Party>
+      <cbc:EndpointID schemeID="EM">eingang@kunde-beispiel.example</cbc:EndpointID>
       <cac:PostalAddress>
```

[Alle Fälle](../../README.md)
