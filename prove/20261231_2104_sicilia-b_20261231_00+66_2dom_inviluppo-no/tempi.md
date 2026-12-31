# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1427 | 19693 | 13.800 | 13.887 | 7.13 |
| d02 | 3066 | 16060 | 5.238 | 5.235 | 5.11 |

- Scrittura dei file: 178 s in tutto.
- Tempo di WRF misurato dal flusso: 19801 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 46.3 minuti di runner.**
- **Costante: 0.82 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_18:00:18 → 2027-01-03_02:58:57.
- d02 parte alle 2027-01-02_21:00:06: prima 4.3 minuti di runner per ora, dopo 62.4.
