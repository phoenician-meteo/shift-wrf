# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1616 | 14681 | 9.085 | 9.136 | 9.43 |
| d02 | 3757 | 11982 | 3.189 | 3.188 | 7.31 |

- Scrittura dei file: 195 s in tutto.
- Tempo di WRF misurato dal flusso: 14771 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.1 minuti di runner.**
- **Costante: 0.77 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_18:00:21 → 2027-01-03_07:00:00.
- d02 parte alle 2027-01-02_21:00:06: prima 2.2 minuti di runner per ora, dopo 32.8.
