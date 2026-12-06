"""4.02 - Înmulțirea și împărțirea cu numere cu bară: cifrele mari devin cifre mici negative și transporturile dispar."""
from nucleu import concept
from concepte.c_3_07 import imparte_negativ
from concepte.c_4_01 import scrie_cu_bare


def _cu_bara(x):
    """Un număr de două cifre cu unitățile 6..9 scris cu bară: 29 -> [3, -1]."""
    return [x // 10 + 1, x % 10 - 10]


def _oglinda_2_06(x, y):
    """Perechile pentru 2.06: aceleași zeci și unitățile fac 10, sau zecile fac 10 și unitățile egale."""
    a, b, c, d = x // 10, x % 10, y // 10, y % 10
    return (a == c and b + d == 10) or (a + c == 10 and b == d)


def _mic(nivel, rng):
    """(a b̄) × c: fiecare cifră se înmulțește separat, cifra cu bară rămâne de o cifră (b·c ≤ 9)."""
    hi_a, hi_b, hi_c = (9, 4, 5) if nivel == "usor" else (5, 3, 3)
    while True:
        a, b, c = rng.randint(2, hi_a), rng.randint(1, hi_b), rng.randint(2, hi_c)
        if b * c <= 9:
            break
    rezultat = scrie_cu_bare([a * c, -b * c])
    return {"enunt": f"({scrie_cu_bare([a, -b])}) × {c}", "raspuns": f"{(10 * a - b) * c} ({rezultat})"}


@concept("4.02")
def ex_4_02(nivel, rng, i=0):
    """Înmulțirea și împărțirea cu numere cu bară.

    Ușor: (a b̄) × c, a în 2..9, b în 1..4, c în 2..5, cu b·c ≤ 9 -> produsul, cu forma cu bare în paranteză.
    Mediu, pe rând (i % 2):
          ab × cd cu primul factor terminat în 8 sau 9 (zecile 1..8), scris cu bară, celălalt cu cifrele 1..5
          (fără 11) -> produsul prin vertical și încrucișat cu cifra negativă;
          ab × c cu ab terminat în 7, 8, 9, pe care copilul îl rescrie singur (49 × 4 -> 5 1̄ × 4 -> 20 4̄),
          c în 3..9 cu (10 − u)·c ≤ 9.
    Greu, pe rând (i % 2):
          ab × cd cu ambii factori terminați în 7, 8, 9 (zecile 1..8), amândoi scriși cu bară, fără perechile
          pentru 2.06;
          împărțire cu indicator negativ: abc ÷ d, d în 27..89 cu unitățile 7, 8, 9 (58 scris 6 2̄),
          drum curat, câtul de două cifre.
    Oral: (a b̄) × c, a în 2..5, b în 1..3, c în 2..3.
    """
    if nivel in ("usor", "oral"):
        return _mic(nivel, rng)
    if nivel == "mediu":
        if i % 2 == 0:
            while True:
                x = rng.randint(1, 8) * 10 + rng.choice((8, 9))
                y = rng.randint(1, 5) * 10 + rng.randint(1, 5)
                if y != 11:
                    break
            return {"enunt": f"{x} × {y}, cu {x} scris {scrie_cu_bare(_cu_bara(x))}", "raspuns": str(x * y)}
        while True:
            x, c = rng.randint(1, 9) * 10 + rng.randint(7, 9), rng.randint(3, 9)
            if (10 - x % 10) * c <= 9:
                break
        forma = scrie_cu_bare([(x // 10 + 1) * c, (x % 10 - 10) * c])
        return {"enunt": f"Rescrie cu bară și înmulțește: {x} × {c}", "raspuns": f"{x * c} ({forma})"}
    if i % 2 == 0:
        while True:
            x, y = sorted(rng.randint(1, 8) * 10 + rng.randint(7, 9) for _ in range(2))
            if not _oglinda_2_06(x, y):
                break
        return {"enunt": f"{x} × {y}, cu {scrie_cu_bare(_cu_bara(x))} și {scrie_cu_bare(_cu_bara(y))}",
                "raspuns": str(x * y)}
    while True:
        d = rng.randint(2, 8) * 10 + rng.randint(7, 9)
        n = rng.randint(100, 999)
        if n // d >= 10 and imparte_negativ(n, d):
            q, r = divmod(n, d)
            return {"enunt": f"Câtul și restul, cu {d} scris {scrie_cu_bare(_cu_bara(d))}: {n} ÷ {d}",
                    "raspuns": f"{q} rest {r}"}
