#!/usr/bin/env python3
"""Schreibt faelle.json, die README je Fall und die Tabellen in README.md und README.en.md."""
import difflib
import json
import re
from pathlib import Path

from faelle import F
from pdf_faelle import P

WURZEL = Path(__file__).resolve().parent.parent
GRUPPEN = {
    "a": ("Datei ist kaputt", "Broken file"),
    "b": ("Pflichtangaben fehlen", "Missing mandatory data"),
    "c": ("Falsch gerechnet", "Wrong arithmetic"),
    "d": ("Falsche Codes und Sonderfälle", "Wrong codes and special cases"),
    "e": ("Prüfer sagt Ja, Rechnung ist trotzdem falsch", "Validator says yes, invoice is still wrong"),
    "f": ("ZUGFeRD-PDF", "ZUGFeRD PDF"),
}
BESONDERE = {"XML": "kein lesbares XML", "XSD": "Schemafehler", "KEIN-SZENARIO": "kein passendes Prüfszenario"}


def meldung(codes, pdf, ok):
    if pdf:
        return "keine" if ok else "ungültig (Mustang)"
    return ", ".join(BESONDERE.get(c, f"`{c}`") for c in codes) or "keine"


def main():
    liste, tabellen = [], {"de": "", "en": ""}
    letzte = None
    for f in F + P:
        pdf = f["id"][0] == "f"
        endung = "pdf" if pdf else "xml"
        ordner = f"faelle/{f['id']}"
        codes = f.get("erwartet", [])
        liste.append(dict(id=f["id"], titel=f["titel"], title_en=f["title_en"], gruppe=GRUPPEN[f["id"][0]][0], format=endung,
                          syntax="zugferd" if pdf else f["basis"], pruefer_akzeptiert=f["annahme"], meldungen=codes, was=f["was"], warum=f["warum"], loesung=f["fix"],
                          dateien={"kaputt": f"{ordner}/kaputt.{endung}", "korrigiert": f"{ordner}/korrigiert.{endung}"}))
        text = [f"# {f['id'][:3].upper()}: {f['titel']}", "", f"*{f['title_en']}*", "",
                f"**Was ist kaputt?** {f['was']}", "", f"**Warum ist das ein Problem?** {f['warum']}", "", f"**So geht es richtig:** {f['fix']}", "",
                f"**Offizieller Prüfer:** {'nimmt die Rechnung an ⚠️' if f['annahme'] else 'lehnt die Rechnung ab'} · Meldungen: {meldung(codes, pdf, f['annahme'])}", ""]
        if f.get("quelle"):
            text += [f"**Quelle:** [{f['quelle'][0]}]({f['quelle'][1]})", ""]
        text += [f"Dateien: [kaputt.{endung}](kaputt.{endung}) · [korrigiert.{endung}](korrigiert.{endung})", ""]
        if not pdf and f["bytes"] not in ("latin1", "kurz"):
            a, b = ((WURZEL / ordner / f"{n}.xml").read_text(encoding="utf-8").splitlines() for n in ("kaputt", "korrigiert"))
            diff = list(difflib.unified_diff(a, b, "kaputt.xml", "korrigiert.xml", n=1, lineterm=""))
            if len(diff) < 60:
                text += ["## Unterschied", "", "```diff", *diff, "```", ""]
        text += ["[Alle Fälle](../../README.md)", ""]
        (WURZEL / ordner / "README.md").write_text("\n".join(text), encoding="utf-8")
        if f["id"][0] != letzte:
            letzte = f["id"][0]
            de, en = GRUPPEN[letzte]
            tabellen["de"] += f"\n### {letzte.upper()}: {de}\n\n| Fall | Fehler | Prüfer | Meldungen |\n|---|---|---|---|\n"
            tabellen["en"] += f"\n### {letzte.upper()}: {en}\n\n| Case | Error | Validator | Codes |\n|---|---|---|---|\n"
        link = f"[{f['id'][:3].upper()}]({ordner}/)"
        tabellen["de"] += f"| {link} | {f['titel']} | {'⚠️ nimmt an' if f['annahme'] else '❌ lehnt ab'} | {meldung(codes, pdf, f['annahme'])} |\n"
        en = {"keine": "none", "ungültig (Mustang)": "invalid (Mustang)", "kein lesbares XML": "not well-formed", "Schemafehler": "schema error", "kein passendes Prüfszenario": "no matching scenario"}
        m = meldung(codes, pdf, f["annahme"])
        tabellen["en"] += f"| {link} | {f['title_en']} | {'⚠️ accepts' if f['annahme'] else '❌ rejects'} | {en.get(m, m)} |\n"
    (WURZEL / "faelle.json").write_text(json.dumps({"version": 1, "geprueft_mit": {"xml": "KoSIT-Validator 1.6.3, XRechnung-Konfiguration 3.0.2 vom 2026-08-31", "pdf": "Mustang 2.27.0"}, "faelle": liste}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n, ja = len(liste), sum(f["pruefer_akzeptiert"] for f in liste)
    for sprache, name in (("de", "README.md"), ("en", "README.en.md")):
        pfad = WURZEL / name
        t = pfad.read_text(encoding="utf-8")
        t = re.sub(r"(<!-- faelle -->\n).*?(<!-- /faelle -->)", lambda m: m[1] + tabellen[sprache] + "\n" + m[2], t, flags=re.S)
        t = re.sub(r"<!--n-->\d*<!--/n-->", f"<!--n-->{n}<!--/n-->", t)
        t = re.sub(r"<!--ja-->\d*<!--/ja-->", f"<!--ja-->{ja}<!--/ja-->", t)
        pfad.write_text(t, encoding="utf-8")
    print(n, "Fälle dokumentiert, davon", ja, "trotz Fehler angenommen")


if __name__ == "__main__":
    main()
