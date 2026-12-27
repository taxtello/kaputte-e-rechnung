# C08: Bruttosumme falsch (CII)

*Wrong grand total (CII)*

**Was ist kaputt?** In der CII-Fassung steht als Bruttosumme 1910.00 statt 1190.00, ein Zahlendreher.

**Warum ist das ein Problem?** Gut, um zu prüfen, ob eine Software auch bei CII nachrechnet.

**So geht es richtig:** Bruttosumme aus Nettosumme und Steuer berechnen.

**Offizieller Prüfer:** lehnt die Rechnung ab · Meldungen: `BR-CO-15`, `BR-CO-16`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -142,3 +142,3 @@
         <ram:TaxTotalAmount currencyID="EUR">190.00</ram:TaxTotalAmount>
-        <ram:GrandTotalAmount>1910.00</ram:GrandTotalAmount>
+        <ram:GrandTotalAmount>1190.00</ram:GrandTotalAmount>
         <ram:DuePayableAmount>1190.00</ram:DuePayableAmount>
```

[Alle Fälle](../../README.md)
