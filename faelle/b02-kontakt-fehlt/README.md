# B02: Ansprechpartner des Verkäufers fehlt

*Seller contact missing*

**Was ist kaputt?** Die ganze Gruppe BG-6 mit Name, Telefon und E-Mail fehlt.

**Warum ist das ein Problem?** Die XRechnung verlangt einen Kontakt. In der EU-Norm ist er freiwillig, deshalb fehlt er oft in internationaler Software.

**So geht es richtig:** Name, Telefonnummer und E-Mail des Verkäufers angeben.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DE-2`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -32,2 +32,7 @@
       </cac:PartyLegalEntity>
+      <cac:Contact>
+        <cbc:Name>Mira Muster</cbc:Name>
+        <cbc:Telephone>+49 30 23125000</cbc:Telephone>
+        <cbc:ElectronicMail>mira@studio-beispiel.example</cbc:ElectronicMail>
+      </cac:Contact>
     </cac:Party>
```

[Alle Fälle](../../README.md)
