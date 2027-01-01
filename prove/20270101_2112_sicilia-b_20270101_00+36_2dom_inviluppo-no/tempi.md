# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1445 | 19706 | 13.638 | 13.719 | 7.22 |
| d02 | 3120 | 15899 | 5.096 | 5.087 | 5.20 |

- Scrittura dei file: 203 s in tutto.
- Tempo di WRF misurato dal flusso: 19801 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 45.7 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_12:00:18 → 2027-01-02_21:55:32.
- d02 parte alle 2027-01-02_15:00:06: prima 5.0 minuti di runner per ora, dopo 61.1.
