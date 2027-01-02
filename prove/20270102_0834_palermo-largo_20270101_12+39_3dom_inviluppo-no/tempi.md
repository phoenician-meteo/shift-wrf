# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14343 | 10.245 | 10.289 | 7.00 |
| d02 | 4200 | 12449 | 2.964 | 2.969 | 7.00 |
| d03 | 9600 | 7943 | 0.827 | 0.827 | 4.00 |

- Scrittura dei file: 57 s in tutto.
- Tempo di WRF misurato dal flusso: 14522 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 34.3 minuti di runner.**
- **Costante: 1.15 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_03:00:18 → 2027-01-03_10:00:00.
- d03 parte alle 2027-01-03_06:00:01: prima 12.5 minuti di runner per ora, dopo 50.4.
