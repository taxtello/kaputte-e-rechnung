# B11: Käuferreferenz fehlt (CII)

*Buyer reference missing (CII)*

**Was ist kaputt?** Derselbe Fehler wie in B01, diesmal in der CII-Schreibweise.

**Warum ist das ein Problem?** Gut, um zu prüfen, ob eine Software beide Schreibweisen gleich behandelt.

**So geht es richtig:** `ram:BuyerReference` ausgeben.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-DE-15`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -73,2 +73,3 @@
     <ram:ApplicableHeaderTradeAgreement>
+      <ram:BuyerReference>Projekt Website</ram:BuyerReference>
       <ram:SellerTradeParty>
```

[Alle Fälle](../../README.md)
