#!/usr/bin/env python3
"""Erzeugt alle XML-Fälle unter faelle/. Nur Standardbibliothek."""
import re
from pathlib import Path

import basis
from faelle import F

ZIEL = Path(__file__).resolve().parent.parent / "faelle"
BASIS = {"ubl": basis.UBL, "cii": basis.CII}


def ersetze(text, paare, id):
    for paar in paare:
        alt, neu, n = (*paar, 1)[:3]
        if text.count(alt) != n:
            raise SystemExit(f"{id}: {text.count(alt)} statt {n} Treffer für {alt[:70]!r}")
        text = text.replace(alt, neu)
    return text


def baue(f):
    gut = ersetze(BASIS[f["basis"]], f["gut"], f["id"])
    kaputt = ersetze(gut, f["kaputt"], f["id"])
    art = f["bytes"]
    if art == "kurz":
        return gut.encode(), kaputt.encode()[:3000]
    if art == "latin1":
        return gut.encode(), kaputt.encode("latin-1")
    if art == "ohne-positionen":
        kaputt = re.sub(r"  <cac:InvoiceLine>.*</cac:InvoiceLine>\n", "", kaputt, flags=re.S)
    if art == "basis-mit-19":
        kaputt = basis.UBL.replace("  <cbc:DocumentCurrencyCode>", "  <cbc:Note>Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.</cbc:Note>\n  <cbc:DocumentCurrencyCode>")
    if gut == kaputt:
        raise SystemExit(f"{f['id']}: beide Fassungen sind gleich")
    return gut.encode(), kaputt.encode()


if __name__ == "__main__":
    for f in F:
        ordner = ZIEL / f["id"]
        ordner.mkdir(parents=True, exist_ok=True)
        gut, kaputt = baue(f)
        (ordner / "korrigiert.xml").write_bytes(gut)
        (ordner / "kaputt.xml").write_bytes(kaputt)
    print(len(F), "Fälle erzeugt")
