# CTOAi-CTFGen

Generator **edukacyjnych** zadań RE/CTF. Zadania to wławne stringi i quizy
analizy kodu — **bez malware, bez crackme chronionego softu**.

## Typy zadan
- `hidden-string` — flaga ukryta w blobie bajtow (szukaj `FLAG{`)
- `code-quiz` — blad w kodzie (np. `=` zamiast `==`), pytanie o zachowanie

## Uzycie

```bash
python src/ctfgen.py
# -> samples/*.json (challenge) + *.solution.txt + pack_manifest.json
```

## Bezpieczenstwo
To narzedzie edukacyjne. Flagi sa losowe, zadania nie naruszaja zadnego
oprogramowania chronionego. Nie nadaje sie do tworzenia malware.

## Powiazane
- Audyt C++/Lua: https://ctoai-funnel.fly.dev/ (CTF pack 19 €)


## Free Tool & Pro Version

Start free: **[CTOAi-Lint](https://github.com/famatyyk/CTOAi-Lint)** — `pip install git+https://github.com/famatyyk/CTOAi-Lint` (C++/Lua/Python static linter, zero deps).

Need a full audit (C++, Lua, Python, JS, TS, CMake, GitHub Action CI)? → **[CTOAi Funnel](https://ctoai-funnel.fly.dev/)**
