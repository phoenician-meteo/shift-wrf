# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2280 | 19045 | 8.353 | 8.385 | 13.30 |
| d02 | 5279 | 15197 | 2.879 | 2.876 | 10.26 |

- Scrittura dei file: 175 s in tutto.
- Tempo di WRF misurato dal flusso: 19140 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 24.0 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:18 → 2027-01-02_01:00:00.
- d02 parte alle 2027-01-01_15:00:06: prima 2.6 minuti di runner per ora, dopo 29.1.
