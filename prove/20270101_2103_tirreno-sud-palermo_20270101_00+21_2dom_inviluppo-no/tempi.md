# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 9092 | 3.031 | 3.029 | 15.00 |
| d02 | 9000 | 1732 | 0.192 | 0.192 | 15.00 |

- Scrittura dei file: 49 s in tutto.
- Tempo di WRF misurato dal flusso: 9185 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 10.1 minuti di runner.**
- **Costante: 1.04 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_21:00:18 → 2027-01-02_12:00:00.
