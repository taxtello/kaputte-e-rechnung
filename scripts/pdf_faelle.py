#!/usr/bin/env python3
"""Erzeugt die ZUGFeRD-Fälle unter faelle/f*. Braucht weasyprint, pikepdf und die Mustang-CLI.

Aufruf: python3 scripts/pdf_faelle.py <Pfad zu Mustang-CLI.jar>
"""
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import basis

ZIEL = Path(__file__).resolve().parent.parent / "faelle"
EN = basis.CII.replace(basis.XR, "urn:cen.eu:en16931:2017")

P = [
    dict(id="f01-pdf-ohne-xml", titel="Normales PDF statt E-Rechnung", title_en="Plain PDF without embedded XML",
         was="Das PDF sieht genauso aus wie eine ZUGFeRD-Rechnung, enthält aber keine XML-Daten.",
         warum="Seit 2025 gilt ein einfaches PDF nicht mehr als E-Rechnung, sondern als „sonstige Rechnung“. Am Bildschirm ist der Unterschied nicht zu sehen.",
         fix="Rechnung aus der Software als ZUGFeRD oder XRechnung ausgeben. Beim Empfang im PDF nach der eingebetteten Datei `factur-x.xml` suchen.",
         annahme=False, quelle=("§ 14 Abs. 1 UStG", "https://www.gesetze-im-internet.de/ustg_1980/__14.html")),
    dict(id="f02-falscher-dateiname", titel="XML unter falschem Namen eingebettet", title_en="Embedded XML has the wrong file name",
         was="Die Rechnungsdaten stecken im PDF, heißen aber `rechnung.xml` statt `factur-x.xml`.",
         warum="Programme suchen nach dem festgelegten Namen. Sie halten die Datei sonst für ein normales PDF.",
         fix="Einbettung exakt `factur-x.xml` nennen, bei eingebetteter XRechnung `xrechnung.xml`.", annahme=False),
    dict(id="f03-xml-abgeschnitten", titel="Eingebettetes XML ist beschädigt", title_en="Embedded XML is truncated",
         was="Das PDF lässt sich normal öffnen, das XML darin bricht aber nach der Hälfte ab.",
         warum="Beim Ansehen fällt nichts auf. Erst der Import in die Buchhaltung scheitert.",
         fix="Nach dem Erzeugen das XML wieder aus dem PDF lesen und prüfen.", annahme=False),
    dict(id="f04-bild-und-daten-verschieden", titel="PDF zeigt 1.190 €, die Daten sagen 1.785 €", title_en="Visible PDF and embedded data disagree",
         was="Der sichtbare Teil nennt 1.190,00 €. Im XML steht eine in sich stimmige Rechnung über 1.785,00 €.",
         warum="Prüfprogramme vergleichen Bild und Daten nicht. Der Mensch gibt 1.190 € frei, die Software überweist 1.785 €.",
         fix="PDF und XML immer aus demselben Datensatz erzeugen. Beim Empfang die Beträge aus dem XML anzeigen, nicht nur das PDF.", annahme=True),
    dict(id="f05-profil-minimum", titel="ZUGFeRD im Profil MINIMUM", title_en="ZUGFeRD profile MINIMUM",
         was="Das PDF enthält XML, aber nur Eckdaten ohne Positionen.",
         warum="Technisch ist die Datei gültiges ZUGFeRD. Die Finanzverwaltung erkennt die Profile MINIMUM und BASIC WL aber nicht als E-Rechnung an.",
         fix="Mindestens das Profil BASIC verwenden, besser EN 16931.", annahme=True,
         quelle=("EY zum BMF-Anwendungsschreiben", "https://www.ey.com/de_de/steuernachrichten/e-rechnung-finales-anwendungsschreiben")),
]


def html():
    zeile = "<tr><td>{}</td><td>{}</td><td class=r>{}</td><td class=r>{}</td></tr>"
    return f"""<!doctype html><html lang="de"><head><title>Rechnung RE-2027-001</title><style>
@page{{size:A4;margin:22mm}}body{{font:10.5pt/1.5 'DejaVu Sans';color:#1b1f24}}h1{{font-size:20pt;margin:14mm 0 4mm}}
table{{width:100%;border-collapse:collapse;margin:8mm 0}}td,th{{padding:2.5mm 0;border-bottom:.3mm solid #cfd4da;text-align:left}}
.r{{text-align:right}}.s td{{border:0;padding:1mm 0}}.g td{{font-weight:bold;font-size:12pt}}small{{color:#59636e}}</style></head><body>
<small>Studio Beispiel, Mira Muster · Musterweg 1 · 12345 Musterstadt</small>
<p>Kunde Beispiel GmbH<br>Beispielallee 2<br>54321 Beispielhausen</p>
<h1>Rechnung RE-2027-001</h1>
<p>Rechnungsdatum und Leistungsdatum: 04.01.2027<br>USt-IdNr.: DE123456789<br>Fällig am: 18.01.2027</p>
<table><tr><th>Leistung</th><th>Menge</th><th class=r>Einzelpreis</th><th class=r>Netto</th></tr>
{zeile.format("Webdesign Startseite", "10 Std.", "95,00 €", "950,00 €")}{zeile.format("Bildlizenz Kopfbereich", "1 Stück", "50,00 €", "50,00 €")}</table>
<table class=s><tr><td>Nettosumme<td class=r>1.000,00 €<tr><td>Umsatzsteuer 19 %<td class=r>190,00 €<tr class=g><td>Zahlbetrag<td class=r>1.190,00 €</table>
<p>IBAN: DE79 0000 0000 1234 5678 90</p><p><small>Testdatei mit erfundenen Daten. Keine echte Rechnung.</small></p></body></html>"""


def minimum():
    x = EN.replace("<ram:ID>urn:cen.eu:en16931:2017</ram:ID>", "<ram:ID>urn:factur-x.eu:1p0:minimum</ram:ID>")
    for muster in (r"    <ram:IncludedSupplyChainTradeLineItem>.*</ram:IncludedSupplyChainTradeLineItem>\n", r"        <ram:DefinedTradeContact>.*?</ram:DefinedTradeContact>\n",
                   r"        <ram:URIUniversalCommunication>.*?</ram:URIUniversalCommunication>\n", r"      <ram:ActualDeliverySupplyChainEvent>.*?</ram:ActualDeliverySupplyChainEvent>\n",
                   r"      <ram:SpecifiedTradeSettlementPaymentMeans>.*?</ram:SpecifiedTradeSettlementPaymentMeans>\n", r"      <ram:ApplicableTradeTax>.*?</ram:ApplicableTradeTax>\n",
                   r"      <ram:SpecifiedTradePaymentTerms>.*?</ram:SpecifiedTradePaymentTerms>\n", r"        <ram:LineTotalAmount>[^\n]*\n"):
        x = re.sub(muster, "", x, flags=re.S)
    x = re.sub(r"<ram:ApplicableHeaderTradeDelivery>\s*</ram:ApplicableHeaderTradeDelivery>", "<ram:ApplicableHeaderTradeDelivery/>", x)
    x = re.sub(r"(<ram:PostalTradeAddress>).*?(          <ram:CountryID>)", r"\1\n\2", x, count=1, flags=re.S)
    return re.sub(r"(Kunde Beispiel GmbH</ram:Name>\n)        <ram:PostalTradeAddress>.*?</ram:PostalTradeAddress>\n", r"\1", x, flags=re.S)


def main(jar):
    import pikepdf
    from weasyprint import HTML

    tmp = Path(tempfile.mkdtemp())
    HTML(string=html()).write_pdf(tmp / "basis.pdf", pdf_variant="pdf/a-3b")
    anders = EN
    for alt, neu in ((">95.00<", ">145.00<"), (">950.00<", ">1450.00<"), (">1000.00<", ">1500.00<"), (">190.00<", ">285.00<"), (">1190.00<", ">1785.00<")):
        assert alt in anders
        anders = anders.replace(alt, neu)

    def kombiniere(name, xml, profil):
        (tmp / f"{name}.xml").write_text(xml, encoding="utf-8")
        subprocess.run(["java", "-jar", jar, "--disable-file-logging", "--action", "combine", "--source", tmp / "basis.pdf", "--source-xml", tmp / f"{name}.xml", "--out", tmp / f"{name}.pdf",
                        "--format", "fx", "--version", "1", "--profile", profil, "--no-additional-attachments"], check=True, capture_output=True, cwd=tmp)
        return (tmp / f"{name}.pdf").read_bytes()

    with ThreadPoolExecutor(3) as pool:
        gut, bild, mini = pool.map(lambda a: kombiniere(*a), [("gut", EN, "E"), ("anders", anders, "E"), ("mini", minimum(), "M")])

    def aendere(fn):
        aus = tmp / "x.pdf"
        with pikepdf.open(tmp / "gut.pdf") as pdf:
            spec = next(o for o in pdf.objects if isinstance(o, pikepdf.Dictionary) and o.get("/Type") == "/Filespec")
            fn(pdf, spec)
            pdf.save(aus)
        return aus.read_bytes()

    def umbenennen(pdf, spec):
        spec.F = spec.UF = pikepdf.String("rechnung.xml")
        pdf.Root.Names.EmbeddedFiles.Names[0] = pikepdf.String("rechnung.xml")

    def kuerzen(pdf, spec):
        strom = spec.EF.F
        strom.write(strom.read_bytes()[:3500])

    kaputt = {"f01": (tmp / "basis.pdf").read_bytes(), "f02": aendere(umbenennen), "f03": aendere(kuerzen), "f04": bild, "f05": mini}
    for p in P:
        ordner = ZIEL / p["id"]
        ordner.mkdir(parents=True, exist_ok=True)
        (ordner / "korrigiert.pdf").write_bytes(gut)
        (ordner / "kaputt.pdf").write_bytes(kaputt[p["id"][:3]])
    print(len(P), "PDF-Fälle erzeugt")


if __name__ == "__main__":
    main(str(Path(sys.argv[1]).resolve()))
