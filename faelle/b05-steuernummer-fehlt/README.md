# B05: Weder Steuernummer noch USt-IdNr.

*No seller tax number or VAT ID*

**Was ist kaputt?** Beim Verkäufer fehlt jede steuerliche Nummer.

**Warum ist das ein Problem?** Bei steuerpflichtigen Umsätzen verlangt die Norm eine davon. Auch das Umsatzsteuergesetz nennt sie als Pflichtangabe.

**So geht es richtig:** USt-IdNr. in BT-31 oder Steuernummer in BT-32 angeben.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DE-16`, `BR-S-02`, `BR-CO-26`

**Quelle:** [§ 14 Abs. 4 UStG](https://www.gesetze-im-internet.de/ustg_1980/__14.html)

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -23,2 +23,8 @@
       </cac:PostalAddress>
+      <cac:PartyTaxScheme>
+        <cbc:CompanyID>DE123456789</cbc:CompanyID>
+        <cac:TaxScheme>
+          <cbc:ID>VAT</cbc:ID>
+        </cac:TaxScheme>
+      </cac:PartyTaxScheme>
       <cac:PartyLegalEntity>
```

[Alle Fälle](../../README.md)
