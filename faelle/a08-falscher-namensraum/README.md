# A08: Falscher XML-Namensraum

*Wrong XML namespace*

**Was ist kaputt?** Der Namensraum der Rechnung endet auf `Invoice-3`. Den gibt es nicht.

**Warum ist das ein Problem?** Für das Programm ist das keine UBL-Rechnung, sondern ein unbekanntes Dokument. Es findet kein passendes Prüfszenario.

**So geht es richtig:** Namensraum exakt aus dem UBL-2.1-Schema übernehmen: `urn:oasis:names:specification:ubl:schema:xsd:Invoice-2`.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: kein passendes Prüfszenario

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -1,3 +1,3 @@
 <?xml version="1.0" encoding="UTF-8"?>
-<ubl:Invoice xmlns:ubl="urn:oasis:names:specification:ubl:schema:xsd:Invoice-3"
+<ubl:Invoice xmlns:ubl="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2"
              xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2"
```

[Alle Fälle](../../README.md)
