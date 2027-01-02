# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2950 | 7669 | 2.600 | 2.596 | 14.75 |

- Scrittura dei file: 81 s in tutto.
- Tempo di WRF misurato dal flusso: 7767 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 8.7 minuti di runner.**
- **Costante: 0.96 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:18 → 2027-01-02_10:00:00.
