# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 16468 | 12.280 | 12.362 | 6.71 |
| d02 | 2802 | 13185 | 4.706 | 4.702 | 4.67 |

- Scrittura dei file: 202 s in tutto.
- Tempo di WRF misurato dal flusso: 16564 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 41.2 minuti di runner.**
- **Costante: 0.73 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_18:00:18 → 2027-01-02_04:00:00.
- d02 parte alle 2027-01-01_21:00:06: prima 4.1 minuti di runner per ora, dopo 56.7.
