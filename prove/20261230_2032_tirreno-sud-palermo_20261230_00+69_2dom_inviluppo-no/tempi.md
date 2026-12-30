# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 8778 | 2.926 | 2.924 | 15.00 |
| d02 | 9000 | 1678 | 0.186 | 0.186 | 15.00 |

- Scrittura dei file: 48 s in tutto.
- Tempo di WRF misurato dal flusso: 8869 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 9.7 minuti di runner.**
- **Costante: 1.00 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_21:00:18 → 2027-01-02_12:00:00.
