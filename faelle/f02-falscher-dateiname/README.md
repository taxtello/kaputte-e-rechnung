# F02: XML unter falschem Namen eingebettet

*Embedded XML has the wrong file name*

**Was ist kaputt?** Die Rechnungsdaten stecken im PDF, heißen aber `rechnung.xml` statt `factur-x.xml`.

**Warum ist das ein Problem?** Programme suchen nach dem festgelegten Namen. Sie halten die Datei sonst für ein normales PDF.

**So geht es richtig:** Einbettung exakt `factur-x.xml` nennen, bei eingebetteter XRechnung `xrechnung.xml`.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: ungültig (Mustang)

Dateien: [kaputt.pdf](kaputt.pdf) · [korrigiert.pdf](korrigiert.pdf)

[Alle Fälle](../../README.md)
