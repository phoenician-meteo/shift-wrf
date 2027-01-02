# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 13394 | 9.988 | 10.054 | 6.71 |
| d02 | 2802 | 10528 | 3.757 | 3.750 | 4.67 |

- Scrittura dei file: 158 s in tutto.
- Tempo di WRF misurato dal flusso: 13489 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 33.5 minuti di runner.**
- **Costante: 0.76 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-04_06:00:18 → 2027-01-04_16:00:00.
- d02 parte alle 2027-01-04_09:00:06: prima 3.8 minuti di runner per ora, dopo 46.0.
