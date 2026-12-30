# Everything measured again in one go

Every program of this repository that has versions in several languages, measured on 30 December 2026 with the Kurz of that day (commit ab6cf28).

- `compare.py` builds, checks and measures them; its first lines say how.
- `results.json` holds the numbers of each program and language. Sealed and strange tasks are averages of three authors. `old` is Kurz before the five optimizations of 30 December, `low` is Kurz with `unsafe:`.
- `repeat.json` holds 25 more runs before and after those optimizations, for the 32 programs whose built file changed: 3 became faster, 3 slower and 26 stayed about the same.

The C versions in `speed` always use 64-bit division, one memory request per object and `qsort`, which flatters Kurz. Leave that folder out of averages.
