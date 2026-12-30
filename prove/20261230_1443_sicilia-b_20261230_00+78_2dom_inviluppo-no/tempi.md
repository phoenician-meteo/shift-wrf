# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 17729 | 13.221 | 13.309 | 6.71 |
| d02 | 2802 | 14192 | 5.065 | 5.056 | 4.67 |

- Scrittura dei file: 204 s in tutto.
- Tempo di WRF misurato dal flusso: 17825 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 44.4 minuti di runner.**
- **Costante: 0.78 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_06:00:18 → 2027-01-02_16:00:00.
- d02 parte alle 2027-01-02_09:00:06: prima 4.7 minuti di runner per ora, dopo 61.0.
