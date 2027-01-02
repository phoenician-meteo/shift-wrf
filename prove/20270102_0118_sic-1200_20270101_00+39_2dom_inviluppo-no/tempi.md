# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1584 | 16518 | 10.428 | 10.486 | 9.24 |
| d02 | 3661 | 13467 | 3.679 | 3.677 | 7.12 |

- Scrittura dei file: 209 s in tutto.
- Tempo di WRF misurato dal flusso: 16613 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 30.0 minuti di runner.**
- **Costante: 0.88 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_15:00:21 → 2027-01-03_04:00:00.
- d02 parte alle 2027-01-02_18:00:06: prima 2.8 minuti di runner per ora, dopo 37.8.
