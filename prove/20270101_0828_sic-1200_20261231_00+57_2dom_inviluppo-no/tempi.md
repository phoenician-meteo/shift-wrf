# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1566 | 13730 | 8.768 | 8.817 | 9.13 |
| d02 | 3615 | 11039 | 3.054 | 3.049 | 7.03 |

- Scrittura dei file: 184 s in tutto.
- Tempo di WRF misurato dal flusso: 13821 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.2 minuti di runner.**
- **Costante: 0.74 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_09:00:21 → 2027-01-02_22:00:00.
- d02 parte alle 2027-01-02_12:00:06: prima 2.6 minuti di runner per ora, dopo 31.8.
