# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 15019 | 11.200 | 11.274 | 6.71 |
| d02 | 2802 | 12013 | 4.287 | 4.284 | 4.67 |

- Scrittura dei file: 192 s in tutto.
- Tempo di WRF misurato dal flusso: 15110 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 37.6 minuti di runner.**
- **Costante: 0.66 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_00:00:18 → 2027-01-02_10:00:00.
- d02 parte alle 2027-01-02_03:00:06: prima 3.7 minuti di runner per ora, dopo 51.8.
