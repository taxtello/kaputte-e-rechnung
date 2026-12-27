#!/usr/bin/env python3
"""Prüft alle Fälle mit dem offiziellen KoSIT-Validator (XML) und mit Mustang (PDF).

Lädt beide Programme beim ersten Lauf nach .werkzeuge/ und vergleicht ihre SHA-256-Summen.
Braucht nur Python und Java.
"""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
CACHE = WURZEL / ".werkzeuge"
WERKZEUGE = {
    "validator.jar": ("https://github.com/itplr-kosit/validator/releases/download/v1.6.3/validator-1.6.3-standalone.jar", "799e64befca97d4080e03608c80b85dd5a5ecc5f4ae4f35d1116ec2855b9a7c9"),
    "regeln.zip": ("https://github.com/itplr-kosit/validator-configuration-xrechnung/releases/download/v2026-08-31/xrechnung-3.0.2-validator-configuration-2026-08-31.zip", "2530cd107c414511c5d0462ec10f886910395abfca820db82e83d70bf01221a8"),
    "mustang.jar": ("https://repo1.maven.org/maven2/org/mustangproject/Mustang-CLI/2.27.0/Mustang-CLI-2.27.0.jar", "b1e6b4acc5ff0ea9458d3c57f21291f2614560a10e9ac9bb47df826b5b7641b0"),
}


def lade(name):
    url, soll = WERKZEUGE[name]
    ziel = CACHE / name
    if not ziel.exists():
        CACHE.mkdir(exist_ok=True)
        print("lade", name)
        urllib.request.urlretrieve(url, ziel)
    if hashlib.sha256(ziel.read_bytes()).hexdigest() != soll:
        ziel.unlink()
        raise SystemExit(f"{name}: Prüfsumme stimmt nicht")
    return ziel


def kosit(dateien):
    jar, regeln = lade("validator.jar"), CACHE / "regeln"
    with zipfile.ZipFile(lade("regeln.zip")) as z:
        z.extractall(regeln)
    aus = Path(tempfile.mkdtemp())
    ein = aus / "ein"
    ein.mkdir()
    for name, pfad in dateien.items():
        (ein / f"{name}.xml").write_bytes(pfad.read_bytes())
    subprocess.run(["java", "-jar", jar, "-s", regeln / "scenarios.xml", "-r", regeln, "-o", aus, *sorted(ein.iterdir())], capture_output=True)
    ergebnis = {}
    for name in dateien:
        t = (aus / f"{name}-report.xml").read_text(encoding="utf-8")
        codes = set(re.findall(r'<rep:message[^>]*?code="([^"]+)"', t))
        if "generic-error" in codes:
            codes = {"XML"}
        elif any(c.startswith("cvc-") for c in codes):
            codes = {"XSD"}
        elif "noScenarioMatched" in t:
            codes = {"KEIN-SZENARIO"}
        ergebnis[name] = ("<rep:accept>" in t, codes)
    return ergebnis


def mustang(pfad):
    r = subprocess.run(["java", "-jar", lade("mustang.jar"), "--disable-file-logging", "--action", "validate", "--source", pfad], capture_output=True, text=True)
    urteile = re.findall(r'<summary status="(\w+)"', r.stdout)
    if not urteile:
        raise SystemExit(f"Mustang liefert kein Ergebnis für {pfad}: {r.stderr[-400:]}")
    return urteile[-1] == "valid"


def main():
    faelle = json.loads((WURZEL / "faelle.json").read_text(encoding="utf-8"))["faelle"]
    xml, pdf = {}, {}
    for f in faelle:
        for art in ("kaputt", "korrigiert"):
            (xml if f["format"] == "xml" else pdf)[f"{f['id']}.{art}"] = WURZEL / f["dateien"][art]
    ergebnis = kosit(xml)
    lade("mustang.jar")
    with ThreadPoolExecutor(3) as pool:
        ergebnis |= {n: (ok, None) for n, ok in zip(pdf, pool.map(mustang, pdf.values()))}
    fehler = []
    for f in faelle:
        ok, codes = ergebnis[f["id"] + ".kaputt"]
        if ok != f["pruefer_akzeptiert"]:
            fehler.append(f"{f['id']}: Urteil {ok}, erwartet {f['pruefer_akzeptiert']}")
        if codes is not None and codes != set(f["meldungen"]):
            fehler.append(f"{f['id']}: Meldungen {sorted(codes)}, erwartet {f['meldungen']}")
        ok, codes = ergebnis[f["id"] + ".korrigiert"]
        if not ok or codes:
            fehler.append(f"{f['id']}: korrigierte Fassung hat Meldungen: {codes}")
    print("\n".join(fehler) or f"{len(faelle)} Fälle geprüft, alles wie erwartet.")
    return bool(fehler)


if __name__ == "__main__":
    sys.exit(main())
