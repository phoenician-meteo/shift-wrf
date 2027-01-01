# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1562 | 15957 | 10.216 | 10.275 | 9.11 |
| d02 | 3603 | 12870 | 3.572 | 3.567 | 7.01 |

- Scrittura dei file: 193 s in tutto.
- Tempo di WRF misurato dal flusso: 16053 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.4 minuti di runner.**
- **Costante: 0.86 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_06:00:21 → 2027-01-01_19:00:00.
- d02 parte alle 2027-01-01_09:00:06: prima 3.0 minuti di runner per ora, dopo 37.1.
