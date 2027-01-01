# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1444 | 19702 | 13.644 | 13.726 | 7.22 |
| d02 | 3117 | 15893 | 5.099 | 5.090 | 5.20 |

- Scrittura dei file: 204 s in tutto.
- Tempo di WRF misurato dal flusso: 19801 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 45.8 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_12:00:18 → 2027-01-02_21:55:09.
- d02 parte alle 2027-01-02_15:00:06: prima 5.0 minuti di runner per ora, dopo 61.1.
