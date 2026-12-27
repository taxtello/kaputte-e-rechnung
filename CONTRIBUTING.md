# Mitmachen

Neue Fälle sind willkommen, wenn der Fehler im Alltag wirklich vorkommt.

**Bitte nie echte Rechnungen einreichen**, auch nicht geschwärzt. Beschreibe den Fehler, wir bauen ihn mit erfundenen Daten nach.

- **Ohne Code:** Issue öffnen und beschreiben, was kaputt war und wer die Rechnung angenommen oder abgelehnt hat.
- **Mit Code:** Fall in `scripts/faelle.py` ergänzen, dann:

```bash
python3 scripts/erzeugen.py
python3 scripts/dokumentieren.py
python3 scripts/pruefen.py
```

Regeln: ein Fehler pro Fall, die korrigierte Fassung besteht ohne Meldung, Dateien unter `faelle/` nie von Hand ändern.
