# A02: Umlaute in Latin-1, obwohl UTF-8 angegeben ist

*Latin-1 bytes in a file declared as UTF-8*

**Was ist kaputt?** Der Kopf sagt UTF-8, die Umlaute sind aber als ISO-8859-1 gespeichert.

**Warum ist das ein Problem?** Strenge Programme brechen beim ersten Umlaut ab, nachsichtige zeigen `M�ller`.

**So geht es richtig:** Die Datei wirklich als UTF-8 speichern. Der Text `encoding="UTF-8"` ändert die Bytes nicht.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: kein lesbares XML

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

[Alle Fälle](../../README.md)
