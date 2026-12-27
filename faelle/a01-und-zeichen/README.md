# A01: Unmaskiertes &-Zeichen im Firmennamen

*Unescaped ampersand in a company name*

**Was ist kaputt?** Im Namen steht `Muster & Söhne` statt `Muster &amp; Söhne`.

**Warum ist das ein Problem?** Damit ist die Datei kein gültiges XML mehr. Kein Programm kann sie lesen, nicht einmal zum Anzeigen.

**So geht es richtig:** XML nie per Textbaustein zusammensetzen, sondern mit einer XML-Bibliothek schreiben. Sie maskiert `&`, `<` und `>` selbst.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: kein lesbares XML

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -51,3 +51,3 @@
       <cac:PartyLegalEntity>
-        <cbc:RegistrationName>Muster & Söhne GmbH</cbc:RegistrationName>
+        <cbc:RegistrationName>Muster &amp; Söhne GmbH</cbc:RegistrationName>
       </cac:PartyLegalEntity>
```

[Alle Fälle](../../README.md)
