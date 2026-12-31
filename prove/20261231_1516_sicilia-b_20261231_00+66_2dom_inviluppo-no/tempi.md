# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1436 | 19700 | 13.719 | 13.805 | 7.18 |
| d02 | 3091 | 16040 | 5.189 | 5.186 | 5.15 |

- Scrittura dei file: 186 s in tutto.
- Tempo di WRF misurato dal flusso: 19800 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 46.0 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_18:00:18 → 2027-01-03_03:02:15.
- d02 parte alle 2027-01-02_21:00:06: prima 4.3 minuti di runner per ora, dopo 61.9.
