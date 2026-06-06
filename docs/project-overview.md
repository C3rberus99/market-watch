# Market Watch — Projekt áttekintés (v1.0)

A Market Watch egy kezdőbarát Python script, amely élő piaci árakat kér le, és CSV fájlba menti azokat.

## Mit csinál?

1. Egy szimbólumlistához (részvények és kripto) lekéri az adatokat a [yfinance](https://github.com/ranaroussi/yfinance) könyvtárral
2. Kiírja minden szimbólum cégnevét és árát a terminálra
3. Az eredményt elmenti a `data/market_data.csv` fájlba

## Mappastruktúra

```
market-watch/
├── src/main.py          # fő script
├── data/                # generált CSV kimenet
├── docs/                # projekt dokumentáció
├── README.md            # gyors útmutató
└── requirements.txt     # Python függőségek
```

## Alapértelmezett szimbólumok

- NVDA (NVIDIA)
- AAPL (Apple)
- TSLA (Tesla)
- BTC-USD (Bitcoin)

Más tickerek figyeléséhez szerkeszd a `symbols` listát a `src/main.py` fájl tetején.

## Ár-visszaesési logika

A Yahoo Finance nem mindig ugyanazt a mezőt adja vissza az aktuális árhoz. A script ebben a sorrendben próbálkozik:

1. Először a `currentPrice` mezőt
2. Ha az hiányzik, akkor a `regularMarketPrice` mezőt

Így különböző eszköztípusoknál is (részvény vs. kripto) megbízhatóan működik.

## Az 1. verzió hatóköre

Az első verzió szándékosan egyszerű: egy script, adatbázis, webszerver és tesztek nélkül. A későbbi verziók további funkciókat kaphatnak.
