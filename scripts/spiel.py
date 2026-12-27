#!/usr/bin/env python3
"""Überträgt zehn Rechnungen aus faelle/ in spiel/index.html, damit Spiel und Testdateien nie auseinanderlaufen."""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
NS = {"a": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2", "b": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"}
# Fall, Fassung, Zeilen die als richtige Antwort zählen (leer = Rechnung stimmt), Auflösung
RUNDEN = [
    ("c05", "kaputt", ["zahl", "bezahlt"], "200 € sind schon bezahlt. Offen sind 990 €, nicht 1.190 €."),
    ("e03", "kaputt", ["pos1"], "10 Stunden zu 85 € sind 850 €, nicht 950 €. Danach stimmt jede Summe, deshalb fällt es kaum auf."),
    ("d03", "korrigiert", [], "Alles richtig. Bei Kleinunternehmern fehlt die Umsatzsteuer zu Recht, und der Hinweis nennt den Grund."),
    ("c01", "kaputt", ["brutto", "zahl"], "1.000,00 € plus 190,00 € sind 1.190,00 €. Hier steht ein Cent zu viel."),
    ("e05", "kaputt", ["faellig", "datum"], "Die Rechnung war fast ein Jahr fällig, bevor sie geschrieben wurde. Ein Klassiker im Januar."),
    ("e09", "kaputt", ["hinweis", "steuer"], "Der Hinweis sagt: keine Umsatzsteuer. Berechnet werden trotzdem 190 €."),
    ("c06", "korrigiert", [], "Alles richtig. Der Rabatt ist abgezogen, und die Steuer ist auf 900 € gerechnet."),
    ("e02", "kaputt", ["leistung"], "Es steht nirgends, wann die Leistung erbracht wurde. Das ist eine Pflichtangabe."),
    ("c03", "kaputt", ["steuer"], "19 % von 1.000 € sind 190 €. Die 160 € wären 16 %."),
    ("e07", "kaputt", ["hinweis", "iban", "zahl"], "Der Hinweis nennt ein „neues Konto“ und einen anderen Betrag als die Rechnung. So arbeiten auch Betrüger."),
]


def lies(pfad):
    w = ET.parse(pfad).getroot()
    t = lambda p, k=w: (k.findtext(p, None, NS) or "").strip()
    s = "a:LegalMonetaryTotal/b:"
    return dict(
        nr=t("b:ID"), datum=t("b:IssueDate"), faellig=t("b:DueDate"), leistung=t("a:Delivery/b:ActualDeliveryDate"), hinweis=t("b:Note") or t(".//b:TaxExemptionReason"),
        von=t("a:AccountingSupplierParty/a:Party/a:PartyLegalEntity/b:RegistrationName"), an=t("a:AccountingCustomerParty/a:Party/a:PartyLegalEntity/b:RegistrationName"),
        ustid=t("a:AccountingSupplierParty/a:Party/a:PartyTaxScheme/b:CompanyID"), iban=t("a:PaymentMeans/a:PayeeFinancialAccount/b:ID"),
        pos=[dict(name=t("a:Item/b:Name", z), menge=t("b:InvoicedQuantity", z), einheit={"HUR": "Std.", "C62": "Stück"}[z.find("b:InvoicedQuantity", NS).get("unitCode")],
                  preis=t("a:Price/b:PriceAmount", z), summe=t("b:LineExtensionAmount", z)) for z in w.findall("a:InvoiceLine", NS)],
        rabatt=t(s + "AllowanceTotalAmount"), netto=t(s + "TaxExclusiveAmount"), satz=t("a:TaxTotal/a:TaxSubtotal/a:TaxCategory/b:Percent"), steuer=t("a:TaxTotal/b:TaxAmount"),
        brutto=t(s + "TaxInclusiveAmount"), bezahlt=t(s + "PrepaidAmount"), zahl=t(s + "PayableAmount"))


def main():
    faelle = {f["id"][:3]: f for f in json.loads((WURZEL / "faelle.json").read_text(encoding="utf-8"))["faelle"]}
    runden = []
    for id, art, ziel, text in RUNDEN:
        f = faelle[id]
        ja = True if art == "korrigiert" else f["pruefer_akzeptiert"]
        runden.append(dict(id=f["id"], ziel=ziel, text=text, prueferRichtig=ja == (not ziel), r=lies(WURZEL / f["dateien"][art])))
    seite = WURZEL / "spiel" / "index.html"
    t = seite.read_text(encoding="utf-8")
    daten = json.dumps(runden, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    t, n = re.subn(r"(/\*daten\*/).*?(/\*ende\*/)", lambda m: m[1] + daten + m[2], t, flags=re.S)
    assert n == 1
    seite.write_text(t, encoding="utf-8")
    print(len(runden), "Runden, Prüfer liegt richtig bei", sum(r["prueferRichtig"] for r in runden))


if __name__ == "__main__":
    main()
