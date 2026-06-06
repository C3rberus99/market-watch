# Market Watch

Kezdőbarát Python projekt, amely yfinance segítségével lekéri a piaci árakat, és CSV fájlba menti azokat.

## Követelmények

- Python 3.10+
- Internetkapcsolat (az adatokat élőben tölti le a Yahoo Finance-ről)

## Telepítés

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Futtatás

A projekt gyökérkönyvtárából:

```bash
python src/main.py
```

A terminálban megjelennek az árak, és a program kiírja az eredményt a `data/market_data.csv` fájlba.

## Projektstruktúra

| Útvonal | Cél |
|---------|-----|
| `src/main.py` | Fő script |
| `data/` | Generált kimenet (CSV) |
| `docs/` | Projekt dokumentáció |

További részletek: [docs/project-overview.md](docs/project-overview.md)

## Verzió

v1.0 — egyetlen script, CSV export, webes felület és adatbázis nélkül.
