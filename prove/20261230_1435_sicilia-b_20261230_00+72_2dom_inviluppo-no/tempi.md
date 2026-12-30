# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 17258 | 12.870 | 12.955 | 6.71 |
| d02 | 2802 | 13839 | 4.939 | 4.935 | 4.67 |

- Scrittura dei file: 207 s in tutto.
- Tempo di WRF misurato dal flusso: 17354 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 43.2 minuti di runner.**
- **Costante: 0.76 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_00:00:18 → 2027-01-02_10:00:00.
- d02 parte alle 2027-01-02_03:00:06: prima 4.2 minuti di runner per ora, dopo 59.5.
