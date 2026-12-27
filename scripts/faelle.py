"""Alle XML-Fälle. `gut` baut aus der Basis die korrekte Rechnung, `kaputt` baut aus ihr die fehlerhafte.

Jede Ersetzung ist (alt, neu) und muss genau einmal passen; mit (alt, neu, n) genau n-mal.
`erwartet` sind die Regelcodes, die der KoSIT-Validator melden muss; `annahme` ist sein Gesamturteil.
"""
from basis import XR

BUYREF = "  <cbc:BuyerReference>Projekt Website</cbc:BuyerReference>\n"
UST_VK = """      <cac:PartyTaxScheme>
        <cbc:CompanyID>DE123456789</cbc:CompanyID>
        <cac:TaxScheme>
          <cbc:ID>VAT</cbc:ID>
        </cac:TaxScheme>
      </cac:PartyTaxScheme>
"""
KONTAKT = """      <cac:Contact>
        <cbc:Name>Mira Muster</cbc:Name>
        <cbc:Telephone>+49 30 23125000</cbc:Telephone>
        <cbc:ElectronicMail>mira@studio-beispiel.example</cbc:ElectronicMail>
      </cac:Contact>
"""
KONTO = """    <cac:PayeeFinancialAccount>
      <cbc:ID>DE79000000001234567890</cbc:ID>
    </cac:PayeeFinancialAccount>
"""
LIEFERUNG = """  <cac:Delivery>
    <cbc:ActualDeliveryDate>2027-01-04</cbc:ActualDeliveryDate>
  </cac:Delivery>
"""
ZAHLUNG_ENDE = "  </cac:PaymentMeans>\n"
SUMMEN = """  <cac:TaxTotal>
    <cbc:TaxAmount currencyID="EUR">190.00</cbc:TaxAmount>"""


def betrag(feld, wert):
    return f'<cbc:{feld} currencyID="EUR">{wert}</cbc:{feld}>'


def bedingung(text):
    return f"{ZAHLUNG_ENDE}  <cac:PaymentTerms>\n    <cbc:Note>{text}</cbc:Note>\n  </cac:PaymentTerms>\n"


RABATT = """  <cac:AllowanceCharge>
    <cbc:ChargeIndicator>false</cbc:ChargeIndicator>
    <cbc:AllowanceChargeReason>Rabatt</cbc:AllowanceChargeReason>
    <cbc:Amount currencyID="EUR">100.00</cbc:Amount>
    <cac:TaxCategory>
      <cbc:ID>S</cbc:ID>
      <cbc:Percent>19</cbc:Percent>
      <cac:TaxScheme>
        <cbc:ID>VAT</cbc:ID>
      </cac:TaxScheme>
    </cac:TaxCategory>
  </cac:AllowanceCharge>
"""
MIT_RABATT = [
    (SUMMEN, RABATT + SUMMEN.replace("190.00", "171.00")),
    (betrag("TaxableAmount", "1000.00"), betrag("TaxableAmount", "900.00")),
    (betrag("TaxAmount", "190.00"), betrag("TaxAmount", "171.00")),
    (betrag("TaxExclusiveAmount", "1000.00"), betrag("TaxExclusiveAmount", "900.00")),
    (betrag("TaxInclusiveAmount", "1190.00"), betrag("TaxInclusiveAmount", "1071.00") + "\n    " + betrag("AllowanceTotalAmount", "100.00")),
    (betrag("PayableAmount", "1190.00"), betrag("PayableAmount", "1071.00")),
]
BEFREIUNG = "        <cbc:TaxExemptionReason>Kein Ausweis von Umsatzsteuer, Kleinunternehmer gemäß § 19 UStG</cbc:TaxExemptionReason>\n"
KLEIN = [
    ("<cbc:ID>S</cbc:ID>", "<cbc:ID>E</cbc:ID>", 3),
    ("        <cbc:Percent>19</cbc:Percent>\n        <cac:TaxScheme>\n          <cbc:ID>VAT</cbc:ID>\n        </cac:TaxScheme>\n      </cac:TaxCategory>",
     "        <cbc:Percent>0</cbc:Percent>\n" + BEFREIUNG + "        <cac:TaxScheme>\n          <cbc:ID>VAT</cbc:ID>\n        </cac:TaxScheme>\n      </cac:TaxCategory>"),
    ("<cbc:Percent>19</cbc:Percent>", "<cbc:Percent>0</cbc:Percent>", 2),
    (betrag("TaxAmount", "190.00"), betrag("TaxAmount", "0.00"), 2),
    (betrag("TaxInclusiveAmount", "1190.00"), betrag("TaxInclusiveAmount", "1000.00")),
    (betrag("PayableAmount", "1190.00"), betrag("PayableAmount", "1000.00")),
]
LASTSCHRIFT = [
    ("<cbc:PaymentMeansCode>58<", "<cbc:PaymentMeansCode>59<"),
    (KONTO, """    <cac:PaymentMandate>
      <cbc:ID>MANDAT-0001</cbc:ID>
      <cac:PayerFinancialAccount>
        <cbc:ID>DE79000000001234567890</cbc:ID>
      </cac:PayerFinancialAccount>
    </cac:PaymentMandate>
"""),
    ("""      <cac:PostalAddress>
        <cbc:StreetName>Musterweg 1<""", """      <cac:PartyIdentification>
        <cbc:ID schemeID="SEPA">DE98ZZZ09999999999</cbc:ID>
      </cac:PartyIdentification>
      <cac:PostalAddress>
        <cbc:StreetName>Musterweg 1<"""),
]
KORREKTUR_BEZUG = """  <cac:BillingReference>
    <cac:InvoiceDocumentReference>
      <cbc:ID>RE-2026-099</cbc:ID>
    </cac:InvoiceDocumentReference>
  </cac:BillingReference>
"""
KORREKTUR = [("<cbc:InvoiceTypeCode>380<", "<cbc:InvoiceTypeCode>384<"), (BUYREF, BUYREF + KORREKTUR_BEZUG)]

F = []


def fall(id, titel, title_en, was, warum, fix, *, kaputt=(), gut=(), basis="ubl", erwartet=(), annahme=False, bytes_=None, quelle=None):
    F.append(dict(id=id, titel=titel, title_en=title_en, was=was, warum=warum, fix=fix, kaputt=list(kaputt), gut=list(gut),
                  basis=basis, erwartet=list(erwartet), annahme=annahme, bytes=bytes_, quelle=quelle))


UST14 = ("§ 14 Abs. 4 UStG", "https://www.gesetze-im-internet.de/ustg_1980/__14.html")
UST14C = ("§ 14c UStG", "https://www.gesetze-im-internet.de/ustg_1980/__14c.html")

# --- A: Die Datei selbst ist kaputt -------------------------------------------------
fall("a01-und-zeichen", "Unmaskiertes &-Zeichen im Firmennamen", "Unescaped ampersand in a company name",
     "Im Namen steht `Muster & Söhne` statt `Muster &amp; Söhne`.",
     "Damit ist die Datei kein gültiges XML mehr. Kein Programm kann sie lesen, nicht einmal zum Anzeigen.",
     "XML nie per Textbaustein zusammensetzen, sondern mit einer XML-Bibliothek schreiben. Sie maskiert `&`, `<` und `>` selbst.",
     gut=[("Kunde Beispiel GmbH", "Muster &amp; Söhne GmbH")], kaputt=[("&amp;", "&")], erwartet=["XML"])
fall("a02-falsche-kodierung", "Umlaute in Latin-1, obwohl UTF-8 angegeben ist", "Latin-1 bytes in a file declared as UTF-8",
     "Der Kopf sagt UTF-8, die Umlaute sind aber als ISO-8859-1 gespeichert.",
     "Strenge Programme brechen beim ersten Umlaut ab, nachsichtige zeigen `M�ller`.",
     "Die Datei wirklich als UTF-8 speichern. Der Text `encoding=\"UTF-8\"` ändert die Bytes nicht.",
     gut=[("Mira Muster</cbc:Name>", "Mira Müller</cbc:Name>")], bytes_="latin1", erwartet=["XML"])
fall("a03-abgeschnitten", "Datei bricht mitten im Text ab", "Truncated file",
     "Die letzten Zeilen fehlen, zum Beispiel nach einem abgebrochenen Download.",
     "Ohne das schließende Element ist das XML unvollständig und unlesbar.",
     "Datei neu anfordern oder neu erzeugen. Fehlende Teile nie von Hand ergänzen.",
     bytes_="kurz", erwartet=["XML"])
fall("a04-komma-statt-punkt", "Betrag mit deutschem Komma", "Decimal comma instead of a decimal point",
     "Der Zahlbetrag steht als `1190,00` in der Datei.",
     "XML-Zahlen brauchen einen Punkt. Der Betrag ist damit gar keine Zahl.",
     "Beträge unabhängig von der Spracheinstellung mit Punkt und ohne Tausendertrennzeichen schreiben: `1190.00`.",
     kaputt=[(betrag("PayableAmount", "1190.00"), betrag("PayableAmount", "1190,00"))], erwartet=["XSD"])
fall("a05-deutsches-datum", "Datum als TT.MM.JJJJ", "German date format",
     "Das Rechnungsdatum steht als `04.01.2027` in der Datei.",
     "Das Schema verlangt JJJJ-MM-TT. So lässt sich das Datum nicht einlesen.",
     "Datum als `2027-01-04` ausgeben.",
     kaputt=[("<cbc:IssueDate>2027-01-04<", "<cbc:IssueDate>04.01.2027<")], erwartet=["XSD"])
fall("a06-falsche-reihenfolge", "Richtige Felder, falsche Reihenfolge", "Valid elements in the wrong order",
     "Die Rechnungsart steht vor der Rechnungsnummer.",
     "In UBL ist die Reihenfolge der Elemente fest vorgeschrieben. Die Datei sieht vollständig aus und fällt trotzdem durch.",
     "Elemente in der Reihenfolge des Schemas ausgeben.",
     kaputt=[("  <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>\n", ""), ("  <cbc:ID>RE-2027-001</cbc:ID>\n", "  <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>\n  <cbc:ID>RE-2027-001</cbc:ID>\n")], erwartet=["XSD"])
fall("a07-waehrung-fehlt-am-betrag", "Betrag ohne Währungsangabe", "Amount without currencyID",
     "Am Zahlbetrag fehlt das Attribut `currencyID`.",
     "Jeder Betrag in UBL muss seine Währung selbst nennen. Die Währung im Kopf reicht nicht.",
     "`currencyID=\"EUR\"` an jedem Betrag ausgeben.",
     kaputt=[(betrag("PayableAmount", "1190.00"), "<cbc:PayableAmount>1190.00</cbc:PayableAmount>")], erwartet=["XSD"])
fall("a08-falscher-namensraum", "Falscher XML-Namensraum", "Wrong XML namespace",
     "Der Namensraum der Rechnung endet auf `Invoice-3`. Den gibt es nicht.",
     "Für das Programm ist das keine UBL-Rechnung, sondern ein unbekanntes Dokument. Es findet kein passendes Prüfszenario.",
     "Namensraum exakt aus dem UBL-2.1-Schema übernehmen: `urn:oasis:names:specification:ubl:schema:xsd:Invoice-2`.",
     kaputt=[("xsd:Invoice-2", "xsd:Invoice-3")], erwartet=["KEIN-SZENARIO"])
fall("a09-alte-xrechnung-version", "Kennung einer alten XRechnung-Version", "Outdated XRechnung specification identifier",
     "Die Datei nennt sich XRechnung 2.3. Geprüft wird gegen Version 3.0.",
     "Die Kennung entscheidet, welche Regeln gelten. Eine veraltete Kennung passt zu keinem aktuellen Szenario, auch wenn sonst alles stimmt.",
     f"Aktuelle Kennung verwenden: `{XR}`. Danach neu prüfen, denn auch Regeln haben sich geändert.",
     kaputt=[(XR, "urn:cen.eu:en16931:2017#compliant#urn:xoev-de:kosit:standard:xrechnung_2.3")], erwartet=["KEIN-SZENARIO"])
fall("a10-cii-datumsformat", "CII-Datum mit Bindestrichen", "CII date with hyphens",
     "In der CII-Fassung steht `2027-01-04`, obwohl das Format 102 `JJJJMMTT` bedeutet.",
     "UBL und CII schreiben Datumsangaben verschieden. Wer beide erzeugt, verwechselt sie leicht.",
     "In CII mit `format=\"102\"` ohne Bindestriche schreiben: `20270104`.", basis="cii",
     kaputt=[("""<ram:IssueDateTime>
      <udt:DateTimeString format="102">20270104""", """<ram:IssueDateTime>
      <udt:DateTimeString format="102">2027-01-04""")], erwartet=["CII-DT-097", "BR-TMP-7"])

# --- B: Pflichtangaben --------------------------------------------------------------
fall("b01-kaeuferreferenz-fehlt", "Käuferreferenz fehlt", "Buyer reference missing",
     "Das Feld BT-10 (`BuyerReference`) ist nicht da.",
     "Die XRechnung verlangt es immer. Bei Behörden steht hier die Leitweg-ID, bei Firmen eine Referenz des Kunden.",
     "Leitweg-ID oder Referenz beim Kunden erfragen und in BT-10 eintragen.",
     kaputt=[(BUYREF, "")], erwartet=["BR-DE-15"])
fall("b02-kontakt-fehlt", "Ansprechpartner des Verkäufers fehlt", "Seller contact missing",
     "Die ganze Gruppe BG-6 mit Name, Telefon und E-Mail fehlt.",
     "Die XRechnung verlangt einen Kontakt. In der EU-Norm ist er freiwillig, deshalb fehlt er oft in internationaler Software.",
     "Name, Telefonnummer und E-Mail des Verkäufers angeben.",
     kaputt=[(KONTAKT, "")], erwartet=["BR-DE-2"])
fall("b03-telefon-fehlt", "Telefonnummer fehlt", "Seller phone number missing",
     "Der Kontakt ist da, aber ohne Telefonnummer.",
     "Die XRechnung verlangt alle drei Angaben: Name, Telefon und E-Mail.",
     "BT-42 mit einer Telefonnummer füllen.",
     kaputt=[("        <cbc:Telephone>+49 30 23125000</cbc:Telephone>\n", "")], erwartet=["BR-DE-6", "BR-DE-27"])
fall("b04-ort-fehlt", "Ort des Kunden fehlt", "Buyer city missing",
     "In der Adresse des Kunden fehlt der Ort.",
     "Die XRechnung verlangt Ort und Postleitzahl. Das passiert leicht, wenn beides in einem Feld gespeichert ist.",
     "Postleitzahl und Ort getrennt speichern und getrennt ausgeben.",
     kaputt=[("        <cbc:CityName>Beispielhausen</cbc:CityName>\n", "")], erwartet=["BR-DE-8"])
fall("b05-steuernummer-fehlt", "Weder Steuernummer noch USt-IdNr.", "No seller tax number or VAT ID",
     "Beim Verkäufer fehlt jede steuerliche Nummer.",
     "Bei steuerpflichtigen Umsätzen verlangt die Norm eine davon. Auch das Umsatzsteuergesetz nennt sie als Pflichtangabe.",
     "USt-IdNr. in BT-31 oder Steuernummer in BT-32 angeben.",
     kaputt=[(UST_VK, "")], erwartet=["BR-DE-16", "BR-S-02", "BR-CO-26"], quelle=UST14)
fall("b06-rechnungsnummer-leer", "Rechnungsnummer ist leer", "Empty invoice number",
     "Das Element `ID` ist vorhanden, enthält aber nichts.",
     "Ein leeres Element zählt nicht als Angabe. Oft wurde ein Entwurf ohne Nummer exportiert.",
     "Rechnung erst exportieren, wenn die Nummer vergeben ist. Leere Elemente ganz weglassen.",
     kaputt=[("<cbc:ID>RE-2027-001</cbc:ID>", "<cbc:ID></cbc:ID>")], erwartet=["BR-02", "PEPPOL-EN16931-R008"])
fall("b07-iban-fehlt", "Überweisung ohne Konto", "Credit transfer without an account",
     "Als Zahlungsart steht SEPA-Überweisung, aber es gibt keine Bankverbindung.",
     "Der Kunde weiß nicht, wohin er zahlen soll.",
     "Bei Code 58 oder 30 immer die Gruppe BG-17 mit IBAN ausgeben.",
     kaputt=[(KONTO, "")], erwartet=["BR-DE-23-a", "BR-61", "BR-DE-19"])
fall("b08-zahlungsart-fehlt", "Keine Zahlungsangaben", "Payment instructions missing",
     "Der ganze Block mit Zahlungsart und Konto fehlt.",
     "Die EU-Norm erlaubt das, die XRechnung nicht.",
     "Gruppe BG-16 mit Zahlungsart ausgeben, bei Überweisung mit IBAN.",
     kaputt=[("  <cac:PaymentMeans>\n    <cbc:PaymentMeansCode>58</cbc:PaymentMeansCode>\n" + KONTO + ZAHLUNG_ENDE, "")], erwartet=["BR-DE-1"])
fall("b09-elektronische-adresse-fehlt", "Elektronische Adresse des Kunden fehlt", "Buyer electronic address missing",
     "Die elektronische Adresse BT-49 (`EndpointID`) fehlt beim Kunden.",
     "Sie ist nicht dasselbe wie die E-Mail im Kontakt. Ältere Software kennt das Feld oft nicht.",
     "Für E-Mail `schemeID=\"EM\"` verwenden, für die USt-IdNr. `9930`, für die Leitweg-ID `0204`.",
     kaputt=[("      <cbc:EndpointID schemeID=\"EM\">eingang@kunde-beispiel.example</cbc:EndpointID>\n", "")], erwartet=["PEPPOL-EN16931-R010"])
fall("b10-keine-position", "Rechnung ohne Positionen", "Invoice without line items",
     "Es gibt Summen, aber keine einzige Rechnungsposition.",
     "Eine Rechnung braucht mindestens eine Position. Das passiert, wenn nur die Summen aus einem Alt-System übernommen werden.",
     "Mindestens eine Position mit Bezeichnung, Menge, Einheit und Preis ausgeben.",
     bytes_="ohne-positionen", erwartet=["XSD"])
fall("b11-cii-kaeuferreferenz-fehlt", "Käuferreferenz fehlt (CII)", "Buyer reference missing (CII)",
     "Derselbe Fehler wie in B01, diesmal in der CII-Schreibweise.",
     "Gut, um zu prüfen, ob eine Software beide Schreibweisen gleich behandelt.",
     "`ram:BuyerReference` ausgeben.", basis="cii",
     kaputt=[("      <ram:BuyerReference>Projekt Website</ram:BuyerReference>\n", "")], erwartet=["BR-DE-15"])

# --- C: Falsch gerechnet ------------------------------------------------------------
fall("c01-cent-zu-viel", "Ein Cent zu viel", "Off by one cent",
     "Netto 1000,00 € und Umsatzsteuer 190,00 € ergeben laut Datei 1190,01 €.",
     "Summen müssen auf den Cent stimmen. Ursache ist meist das Rechnen mit Gleitkommazahlen.",
     "In ganzen Cent oder mit Dezimalzahlen rechnen und Summen aus gerundeten Werten bilden.",
     kaputt=[(betrag("TaxInclusiveAmount", "1190.00"), betrag("TaxInclusiveAmount", "1190.01")), (betrag("PayableAmount", "1190.00"), betrag("PayableAmount", "1190.01"))], erwartet=["BR-CO-15"])
fall("c02-positionen-ungleich-summe", "Positionen passen nicht zur Summe", "Line totals do not add up",
     "Die Positionen ergeben 1000,00 €, als Summe steht 1050,00 € da.",
     "Meist wurde eine Position gelöscht, aber die Summe nicht neu berechnet.",
     "Summen immer aus den Positionen berechnen und nie getrennt speichern.",
     kaputt=[(betrag("LineExtensionAmount", "1000.00"), betrag("LineExtensionAmount", "1050.00"))], erwartet=["BR-CO-10", "BR-CO-13"])
fall("c03-steuer-falsch-berechnet", "19 % angegeben, 16 % gerechnet", "VAT amount does not match the rate",
     "Als Steuersatz steht 19 %, der Steuerbetrag entspricht aber 16 %.",
     "Der Fehler ist in sich schlüssig: Alle Summen passen zum falschen Steuerbetrag. Nur der Vergleich mit dem Satz deckt ihn auf.",
     "Steuerbetrag je Steuersatz aus Nettosumme mal Satz berechnen und auf zwei Stellen runden.",
     kaputt=[(betrag("TaxAmount", "190.00"), betrag("TaxAmount", "160.00"), 2), (betrag("TaxInclusiveAmount", "1190.00"), betrag("TaxInclusiveAmount", "1160.00")), (betrag("PayableAmount", "1190.00"), betrag("PayableAmount", "1160.00"))], erwartet=["BR-CO-17", "BR-S-09"])
fall("c04-drei-nachkommastellen", "Drei Nachkommastellen in der Summe", "Three decimal places in a total",
     "Der Nettobetrag der Position steht als `950.001` da.",
     "Summen dürfen höchstens zwei Nachkommastellen haben. Nur Einzelpreise dürfen genauer sein.",
     "Positionssummen auf zwei Stellen runden, bevor sie addiert werden.",
     kaputt=[(betrag("LineExtensionAmount", "950.00"), betrag("LineExtensionAmount", "950.001"))], erwartet=["BR-DEC-23", "UBL-DT-01"])
fall("c05-anzahlung-nicht-abgezogen", "Anzahlung nicht abgezogen", "Prepaid amount not deducted",
     "Es sind 200,00 € als bezahlt angegeben, gefordert wird aber weiter der volle Betrag.",
     "Der Kunde zahlt sonst doppelt.",
     "Zahlbetrag = Bruttosumme − bereits gezahlter Betrag.",
     gut=[(betrag("PayableAmount", "1190.00"), betrag("PrepaidAmount", "200.00") + "\n    " + betrag("PayableAmount", "990.00"))],
     kaputt=[(betrag("PayableAmount", "990.00"), betrag("PayableAmount", "1190.00"))], erwartet=["BR-CO-16"])
fall("c06-rabatt-vergessen", "Rabatt steht da, zählt aber nicht", "Allowance missing from the totals",
     "Ein Rabatt von 100,00 € ist aufgeführt, in den Summen fehlt er.",
     "Die Beschreibung verspricht einen Rabatt, den der Kunde nicht bekommt.",
     "Rabatte auf Belegebene in `AllowanceTotalAmount`, Nettosumme und Steuerbasis berücksichtigen.",
     gut=MIT_RABATT,
     kaputt=[("\n    " + betrag("AllowanceTotalAmount", "100.00"), ""), (betrag("TaxExclusiveAmount", "900.00"), betrag("TaxExclusiveAmount", "1000.00")),
             (betrag("TaxableAmount", "900.00"), betrag("TaxableAmount", "1000.00")), (betrag("TaxAmount", "171.00"), betrag("TaxAmount", "190.00"), 2),
             (betrag("TaxInclusiveAmount", "1071.00"), betrag("TaxInclusiveAmount", "1190.00")), (betrag("PayableAmount", "1071.00"), betrag("PayableAmount", "1190.00"))],
     erwartet=["BR-CO-11", "BR-S-08"])
fall("c07-negativer-einzelpreis", "Gutschriftposition mit negativem Preis", "Negative item price",
     "Eine Position zieht 50,00 € ab, indem der Einzelpreis negativ ist.",
     "Einzelpreise dürfen nie negativ sein. Der Abzug gehört in die Menge.",
     "Menge auf −1 setzen und den Einzelpreis positiv lassen.",
     gut=[('<cbc:InvoicedQuantity unitCode="C62">1<', '<cbc:InvoicedQuantity unitCode="C62">-1<'), (betrag("LineExtensionAmount", "50.00"), betrag("LineExtensionAmount", "-50.00")),
          (betrag("LineExtensionAmount", "1000.00"), betrag("LineExtensionAmount", "900.00")), (betrag("TaxExclusiveAmount", "1000.00"), betrag("TaxExclusiveAmount", "900.00")),
          (betrag("TaxableAmount", "1000.00"), betrag("TaxableAmount", "900.00")), (betrag("TaxAmount", "190.00"), betrag("TaxAmount", "171.00"), 2),
          (betrag("TaxInclusiveAmount", "1190.00"), betrag("TaxInclusiveAmount", "1071.00")), (betrag("PayableAmount", "1190.00"), betrag("PayableAmount", "1071.00"))],
     kaputt=[('unitCode="C62">-1<', 'unitCode="C62">1<'), (betrag("PriceAmount", "50.00"), betrag("PriceAmount", "-50.00"))], erwartet=["BR-27"])
fall("c08-cii-summe-falsch", "Bruttosumme falsch (CII)", "Wrong grand total (CII)",
     "In der CII-Fassung steht als Bruttosumme 1910.00 statt 1190.00, ein Zahlendreher.",
     "Gut, um zu prüfen, ob eine Software auch bei CII nachrechnet.",
     "Bruttosumme aus Nettosumme und Steuer berechnen.", basis="cii",
     kaputt=[("<ram:GrandTotalAmount>1190.00<", "<ram:GrandTotalAmount>1910.00<")], erwartet=["BR-CO-15", "BR-CO-16"])

# --- D: Falsche Codes und Sonderfälle -----------------------------------------------
fall("d01-land-ausgeschrieben", "Land als „Deutschland“", "Country name instead of ISO code",
     "Beim Kunden steht `Deutschland` statt `DE`.",
     "Erlaubt sind nur zweistellige ISO-Codes.",
     "Länder intern als ISO-3166-Code speichern.",
     kaputt=[("Beispielhausen</cbc:CityName>\n        <cbc:PostalZone>54321</cbc:PostalZone>\n        <cac:Country>\n          <cbc:IdentificationCode>DE<", "Beispielhausen</cbc:CityName>\n        <cbc:PostalZone>54321</cbc:PostalZone>\n        <cac:Country>\n          <cbc:IdentificationCode>Deutschland<")], erwartet=["BR-CL-14"])
fall("d02-ustid-ohne-de", "USt-IdNr. ohne „DE“", "VAT ID without country prefix",
     "Als USt-IdNr. steht nur `123456789` da.",
     "Ohne Länderkürzel ist es keine gültige USt-IdNr. Häufig landet hier versehentlich die Steuernummer.",
     "USt-IdNr. mit `DE` ausgeben. Eine Steuernummer gehört in BT-32 mit dem Steuerschema `FC`.",
     kaputt=[(">DE123456789<", ">123456789<")], erwartet=["BR-CO-09"])
fall("d03-kleinunternehmer-ohne-grund", "Kleinunternehmer ohne Hinweis", "VAT exemption without a reason",
     "Die Rechnung weist keine Umsatzsteuer aus, sagt aber nicht warum.",
     "Bei Steuerkategorie `E` verlangt die Norm einen Befreiungsgrund.",
     "Grund in BT-120 angeben, zum Beispiel den Hinweis auf § 19 UStG.",
     gut=KLEIN, kaputt=[(BEFREIUNG, "")], erwartet=["BR-E-10"])
fall("d04-skonto-als-freitext", "Skonto falsch notiert", "Malformed cash discount line",
     "In den Zahlungsbedingungen steht `#SKONTO#TAGE=7#PROZENT=2#`.",
     "Die XRechnung hat für Skonto eine feste Schreibweise mit zwei Nachkommastellen. Zeilen, die mit `#` beginnen, werden streng geprüft.",
     "So schreiben: `#SKONTO#TAGE=7#PROZENT=2.00#`, gefolgt von einem Zeilenumbruch.",
     gut=[(ZAHLUNG_ENDE, bedingung("#SKONTO#TAGE=7#PROZENT=2.00#\n"))], kaputt=[("PROZENT=2.00#", "PROZENT=2#")], erwartet=["BR-DE-18"])
fall("d05-lastschrift-ohne-mandat", "Lastschrift ohne Mandatsreferenz", "Direct debit without a mandate reference",
     "Als Zahlungsart steht SEPA-Lastschrift, die Mandatsreferenz fehlt.",
     "Ohne Referenz kann der Kunde die Abbuchung nicht zuordnen.",
     "Bei Code 59 Mandatsreferenz, Gläubiger-ID und IBAN des Kunden angeben.",
     gut=LASTSCHRIFT, kaputt=[("      <cbc:ID>MANDAT-0001</cbc:ID>\n", "")], erwartet=["PEPPOL-EN16931-R061"])
fall("d06-zeitraum-verdreht", "Leistungszeitraum endet vor dem Beginn", "Billing period ends before it starts",
     "Der Zeitraum läuft vom 31. Januar bis zum 1. Januar 2027.",
     "Meist sind zwei Felder vertauscht.",
     "Schon bei der Eingabe prüfen, dass das Ende nicht vor dem Beginn liegt.",
     gut=[(BUYREF, BUYREF + "  <cac:InvoicePeriod>\n    <cbc:StartDate>2027-01-01</cbc:StartDate>\n    <cbc:EndDate>2027-01-31</cbc:EndDate>\n  </cac:InvoicePeriod>\n"), (LIEFERUNG, "")],
     kaputt=[("<cbc:StartDate>2027-01-01<", "<cbc:StartDate>2027-01-31<"), ("<cbc:EndDate>2027-01-31<", "<cbc:EndDate>2027-01-01<")], erwartet=["BR-29"])
fall("d07-unbekannte-waehrung", "Währung „Euro“ statt „EUR“", "Currency name instead of ISO code",
     "Als Rechnungswährung steht `Euro` in der Datei.",
     "Erlaubt sind nur dreistellige ISO-Codes.",
     "`EUR` ausgeben, im Kopf und an jedem Betrag.",
     kaputt=[("<cbc:DocumentCurrencyCode>EUR<", "<cbc:DocumentCurrencyCode>Euro<")], erwartet=["BR-CL-04", "BR-CO-15"])

# --- E: Der Prüfer sagt Ja, die Rechnung ist trotzdem falsch -------------------------
fall("e01-iban-zahlendreher", "IBAN mit Zahlendreher", "IBAN with swapped digits",
     "Zwei Ziffern der IBAN sind vertauscht, die Prüfsumme stimmt nicht mehr.",
     "Der offizielle Prüfer meldet nur eine Warnung und nimmt die Rechnung an. Wer Warnungen ausblendet, merkt es erst beim Bezahlen.",
     "IBAN-Prüfsumme (Modulo 97) schon bei der Eingabe prüfen und Warnungen anzeigen.",
     kaputt=[("DE79000000001234567890", "DE79000000001234567809")], erwartet=["BR-DE-19"], annahme=True)
fall("e02-leistungsdatum-fehlt", "Leistungsdatum fehlt", "Supply date missing",
     "Nirgends steht, wann die Leistung erbracht wurde.",
     "Der Prüfer gibt nur einen Hinweis. Nach dem Umsatzsteuergesetz gehört der Zeitpunkt der Leistung aber zu den Pflichtangaben.",
     "Lieferdatum (BT-72) oder Leistungszeitraum (BG-14) angeben, auch wenn es dem Rechnungsdatum entspricht.",
     kaputt=[(LIEFERUNG, "")], erwartet=["BR-DE-TMP-32"], annahme=True, quelle=UST14)
fall("e03-menge-mal-preis", "Menge mal Preis ergibt etwas anderes", "Quantity times price does not match the line total",
     "10 Stunden zu 85,00 € sollen 950,00 € ergeben. Richtig wären 850,00 €.",
     "Der Prüfer warnt nur. Die Summen danach passen zusammen, also bleibt die Rechnung gültig.",
     "Positionssumme immer aus Menge und Preis berechnen und beim Empfang nachrechnen.",
     kaputt=[(betrag("PriceAmount", "95.00"), betrag("PriceAmount", "85.00"))], erwartet=["PEPPOL-EN16931-R120"], annahme=True)
fall("e04-leistung-diverses", "Leistung heißt nur „Diverses“", "Meaningless item description",
     "Beide Positionen heißen `Diverses`.",
     "Formal ist das Feld gefüllt. Das Umsatzsteuergesetz verlangt aber Art und Umfang der Leistung.",
     "Leistung so beschreiben, dass ein Außenstehender sie erkennt.",
     kaputt=[("Webdesign Startseite", "Diverses"), ("Bildlizenz Kopfbereich", "Diverses")], annahme=True, quelle=UST14)
fall("e05-faellig-vor-rechnungsdatum", "Fällig vor dem Rechnungsdatum", "Due date before the issue date",
     "Die Rechnung ist vom 4. Januar 2027 und war am 18. Januar 2026 fällig.",
     "Typischer Fehler am Jahreswechsel. Mahnläufe können die Rechnung sofort als überfällig behandeln.",
     "Fälligkeit aus Rechnungsdatum und Zahlungsziel berechnen, nicht eintippen.",
     kaputt=[("<cbc:DueDate>2027-01-18<", "<cbc:DueDate>2026-01-18<")], annahme=True)
fall("e06-datum-in-ferner-zukunft", "Rechnungsdatum im Jahr 2072", "Issue date in the year 2072",
     "Das Rechnungsdatum lautet 2072-01-04, die Ziffern sind vertauscht.",
     "Das Format stimmt, also hat der Prüfer nichts einzuwenden.",
     "Beim Empfang warnen, wenn ein Datum weit in der Zukunft oder Vergangenheit liegt.",
     kaputt=[("<cbc:IssueDate>2027-01-04<", "<cbc:IssueDate>2072-01-04<")], annahme=True)
fall("e07-hinweis-widerspricht", "Hinweistext widerspricht den Daten", "Free-text note contradicts the data",
     "Im Freitext steht eine andere IBAN und ein anderer Betrag als in den Datenfeldern.",
     "Menschen lesen den Text, Programme die Felder. Beide überweisen dann etwas anderes. Auch Betrüger nutzen so etwas.",
     "Keine Zahlungsdaten im Freitext wiederholen. Beim Empfang bei abweichender Bankverbindung nachfragen.",
     kaputt=[("  <cbc:DocumentCurrencyCode>EUR<", "  <cbc:Note>Bitte überweisen Sie 1.290,00 EUR auf unser neues Konto DE02000000000987654321.</cbc:Note>\n  <cbc:DocumentCurrencyCode>EUR<")], annahme=True)
fall("e08-korrektur-ohne-bezug", "Korrekturrechnung ohne Bezug", "Corrected invoice without a reference",
     "Die Rechnung ist als Korrektur (Code 384) markiert, nennt aber die ursprüngliche Rechnung nicht.",
     "Der Prüfer warnt nur. Der Kunde kann die Korrektur nicht zuordnen und bucht womöglich beide.",
     "Nummer der ursprünglichen Rechnung in BG-3 angeben.",
     gut=KORREKTUR, kaputt=[(KORREKTUR_BEZUG, "")], erwartet=["BR-DE-26"], annahme=True)
fall("e09-kleinunternehmer-mit-steuer", "§ 19 im Text, Umsatzsteuer in den Daten", "Small-business note but VAT charged",
     "Im Hinweis steht, dass nach § 19 UStG keine Umsatzsteuer berechnet wird. Die Daten weisen trotzdem 190,00 € aus.",
     "Für den Prüfer ist Freitext nur Text. Steuerlich ist das heikel, denn unberechtigt ausgewiesene Umsatzsteuer kann geschuldet werden.",
     "Steuerkategorie `E` mit 0 % und Befreiungsgrund verwenden, siehe `d03`. Im Zweifel steuerlich beraten lassen.",
     gut=KLEIN,
     bytes_="basis-mit-19", annahme=True, quelle=UST14C)

fall("e10-einheit-stueck", "Einheit „Stk“ statt Code", "Free-text unit instead of a UN/ECE code",
     "Als Einheit steht `Stk` in der Datei.",
     "Einheiten sind genormte Codes, kein freier Text. Die Regel schlägt an, die offizielle XRechnung-Konfiguration stuft sie aber herab: Der KoSIT-Validator nimmt die Rechnung trotzdem an. Andere Prüfer lehnen sie ab.",
     "Übliche Codes: `C62` oder `H87` für Stück, `HUR` für Stunde, `DAY` für Tag, `LS` für pauschal.",
     kaputt=[('unitCode="C62"', 'unitCode="Stk"')], erwartet=["BR-CL-23"], annahme=True)
