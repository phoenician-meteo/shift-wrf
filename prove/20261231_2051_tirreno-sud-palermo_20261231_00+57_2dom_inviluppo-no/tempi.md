# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 9625 | 3.208 | 3.204 | 15.00 |
| d02 | 9000 | 1828 | 0.203 | 0.203 | 15.00 |

- Scrittura dei file: 51 s in tutto.
- Tempo di WRF misurato dal flusso: 9720 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 10.7 minuti di runner.**
- **Costante: 1.10 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_09:00:18 → 2027-01-03_00:00:00.
