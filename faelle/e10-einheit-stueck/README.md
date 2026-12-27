# E10: Einheit „Stk“ statt Code

*Free-text unit instead of a UN/ECE code*

**Was ist kaputt?** Als Einheit steht `Stk` in der Datei.

**Warum ist das ein Problem?** Einheiten sind genormte Codes, kein freier Text. Die Regel schlägt an, die offizielle XRechnung-Konfiguration stuft sie aber herab: Der KoSIT-Validator nimmt die Rechnung trotzdem an. Andere Prüfer lehnen sie ab.

**So geht es richtig:** Übliche Codes: `C62` oder `H87` für Stück, `HUR` für Stunde, `DAY` für Tag, `LS` für pauschal.

**Offizieller Prüfer:** nimmt die Rechnung an ⚠️ · Meldungen: `BR-CL-23`

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -104,3 +104,3 @@
     <cbc:ID>2</cbc:ID>
-    <cbc:InvoicedQuantity unitCode="Stk">1</cbc:InvoicedQuantity>
+    <cbc:InvoicedQuantity unitCode="C62">1</cbc:InvoicedQuantity>
     <cbc:LineExtensionAmount currencyID="EUR">50.00</cbc:LineExtensionAmount>
```

[Alle Fälle](../../README.md)
