# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1612 | 14307 | 8.875 | 8.923 | 9.40 |
| d02 | 3747 | 11558 | 3.085 | 3.081 | 7.29 |

- Scrittura dei file: 192 s in tutto.
- Tempo di WRF misurato dal flusso: 14398 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.5 minuti di runner.**
- **Costante: 0.75 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_12:00:21 → 2027-01-03_01:00:00.
- d02 parte alle 2027-01-02_15:00:06: prima 2.6 minuti di runner per ora, dopo 31.9.
