"""CTOAi-CTFGen — generator edukacyjnych zadan RE/CTF.

Bezpieczne: zadania to wlawne stringi/quizy kodu, NIE malware ani
crackme chronionego softu. Generator produkuje challenge + rozwiazanie.
"""

from __future__ import annotations
import json, os, random, string, hashlib
from dataclasses import dataclass, asdict


@dataclass
class Challenge:
    id: str
    kind: str
    title: str
    prompt: str
    flag: str
    solution: str


def _rand_token(n: int = 8) -> str:
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=n))


def make_hidden_string(level: int = 1) -> Challenge:
    """Ukryty ciag w binarce/pliku — zadanie: znajdz flage."""
    flag = f"FLAG{{{_rand_token(10)}}}"
    # symulujemy "zapis w pliku binarnym" jako hexdump-ready bytes
    filler = os.urandom(64)
    blob = filler + flag.encode() + os.urandom(64)
    cid = f"hs-{_rand_token(4)}"
    return Challenge(
        id=cid,
        kind="hidden-string",
        title=f"Ukryta flaga (poziom {level})",
        prompt=(
            "W dostarczonym blobie bajtow ukryto flagę w formacie FLAG{...}. "
            "Odszukaj ja i podaj."
        ),
        flag=flag,
        solution=f"Flaga to {flag}. Szukaj ciagu 'FLAG{{' w surowych bajtach.",
    )


def make_code_quiz() -> Challenge:
    cid = f"cq-{_rand_token(4)}"
    flag = f"FLAG{{{_rand_token(10)}}}"
    return Challenge(
        id=cid,
        kind="code-quiz",
        title="Analiza kodu (quiz)",
        prompt=(
            "Funkcja below zawiera blad: `if (x = 5)` zamiast `==`. "
            "Co zwroci wywolanie z x=3? (odpowiedz to flaga)"
        ),
        flag=flag,
        solution=f"Przypisanie zwraca 5 (prawda), wiec warunek zawsze prawdziwy. Flaga: {flag}",
    )


def generate_pack(count: int = 3, out_dir: str = "samples") -> list[Challenge]:
    os.makedirs(out_dir, exist_ok=True)
    challenges = []
    makers = [make_hidden_string, make_hidden_string, make_code_quiz]
    for i in range(count):
        maker = makers[i % len(makers)]
        ch = maker(level=(i % 3) + 1) if maker is make_hidden_string else maker()
        challenges.append(ch)
        with open(os.path.join(out_dir, f"{ch.id}.json"), "w", encoding="utf-8") as f:
            json.dump(asdict(ch), f, indent=2, ensure_ascii=False)
        with open(os.path.join(out_dir, f"{ch.id}.solution.txt"), "w", encoding="utf-8") as f:
            f.write(ch.solution + "\n")
    # manifest
    with open(os.path.join(out_dir, "pack_manifest.json"), "w", encoding="utf-8") as f:
        json.dump([asdict(c) for c in challenges], f, indent=2, ensure_ascii=False)
    return challenges


if __name__ == "__main__":
    pk = generate_pack(3)
    print(f"Wygenerowano {len(pk)} zadan:")
    for c in pk:
        print(f"  {c.id} [{c.kind}] -> flag {c.flag}")
