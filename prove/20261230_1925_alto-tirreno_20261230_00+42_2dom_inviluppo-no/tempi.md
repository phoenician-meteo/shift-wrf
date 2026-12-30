# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1536 | 14725 | 9.586 | 9.641 | 7.68 |
| d02 | 3395 | 11630 | 3.426 | 3.422 | 5.66 |

- Scrittura dei file: 155 s in tutto.
- Tempo di WRF misurato dal flusso: 14821 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 32.1 minuti di runner.**
- **Costante: 0.73 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_18:00:18 → 2027-01-01_04:00:00.
- d02 parte alle 2026-12-31_21:00:05: prima 3.4 minuti di runner per ora, dopo 42.1.
