# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1670 | 15642 | 9.367 | 9.416 | 8.35 |
| d02 | 3439 | 12503 | 3.636 | 3.632 | 5.73 |

- Scrittura dei file: 164 s in tutto.
- Tempo di WRF misurato dal flusso: 15734 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 31.4 minuti di runner.**
- **Costante: 0.71 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_18:00:18 → 2027-01-02_04:00:00.
- d02 parte alle 2027-01-01_21:00:04: prima 3.4 minuti di runner per ora, dopo 43.1.
