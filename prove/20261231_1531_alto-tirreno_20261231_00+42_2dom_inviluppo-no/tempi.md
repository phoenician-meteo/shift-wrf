# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1742 | 18277 | 10.492 | 10.545 | 8.71 |
| d02 | 3636 | 14674 | 4.036 | 4.033 | 6.06 |

- Scrittura dei file: 169 s in tutto.
- Tempo di WRF misurato dal flusso: 18373 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 35.1 minuti di runner.**
- **Costante: 0.80 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_18:00:18 → 2027-01-02_04:00:00.
- d02 parte alle 2027-01-01_21:00:05: prima 3.7 minuti di runner per ora, dopo 48.1.
