# B03: Telefonnummer fehlt

*Seller phone number missing*

**Was ist kaputt?** Der Kontakt ist da, aber ohne Telefonnummer.

**Warum ist das ein Problem?** Die XRechnung verlangt alle drei Angaben: Name, Telefon und E-Mail.

**So geht es richtig:** BT-42 mit einer Telefonnummer füllen.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DE-6`, `BR-DE-27`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -34,2 +34,3 @@
         <cbc:Name>Mira Muster</cbc:Name>
+        <cbc:Telephone>+49 30 23125000</cbc:Telephone>
         <cbc:ElectronicMail>mira@studio-beispiel.example</cbc:ElectronicMail>
```

[Alle Fälle](../../README.md)
