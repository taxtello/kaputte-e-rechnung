# E02: Leistungsdatum fehlt

*Supply date missing*

**Was ist kaputt?** Nirgends steht, wann die Leistung erbracht wurde.

**Warum ist das ein Problem?** Der Prüfer gibt nur einen Hinweis. Nach dem Umsatzsteuergesetz gehört der Zeitpunkt der Leistung aber zu den Pflichtangaben.

**So geht es richtig:** Lieferdatum (BT-72) oder Leistungszeitraum (BG-14) angeben, auch wenn es dem Rechnungsdatum entspricht.

**Offizieller Prüfer:** nimmt die Rechnung an ⚠️ · Meldungen: `BR-DE-TMP-32`

**Quelle:** [§ 14 Abs. 4 UStG](https://www.gesetze-im-internet.de/ustg_1980/__14.html)

Dateien: [kaputt.xml](kaputt.xml) · [korrigiert.xml](korrigiert.xml)

## Unterschied

```diff
--- kaputt.xml
+++ korrigiert.xml
@@ -55,2 +55,5 @@
   </cac:AccountingCustomerParty>
+  <cac:Delivery>
+    <cbc:ActualDeliveryDate>2027-01-04</cbc:ActualDeliveryDate>
+  </cac:Delivery>
   <cac:PaymentMeans>
```

[Alle Fälle](../../README.md)
