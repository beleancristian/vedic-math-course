"""2.13 - Șabloanele tablelor pe cercul celor nouă puncte și pătratul vedic: tablele înmulțirii văzute prin suma cifrelor."""
from nucleu import concept, _radacina

FORMA = {
    1: "nouă laturi",
    8: "nouă laturi, ca tabla lui 1, parcurse invers",
    2: "stea cu pasul 2",
    7: "stea cu pasul 2, ca tabla lui 2, parcursă invers",
    4: "stea cu pasul 4",
    5: "stea cu pasul 4, ca tabla lui 4, parcursă invers",
    3: "triunghi",
    6: "triunghi, ca tabla lui 3, parcurs invers",
    9: "stă pe loc",
}
FORMA_SCURT = {1: "nouă laturi", 8: "nouă laturi", 2: "stea cu pasul 2", 7: "stea cu pasul 2",
               4: "stea cu pasul 4", 5: "stea cu pasul 4", 3: "triunghi", 6: "triunghi", 9: "stă pe loc"}


def sir(k, m=1):
    """Sumele cifrelor pentru k × m, k × (m + 1), ..., k × (m + 8)."""
    return [_radacina(k * n) for n in range(m, m + 9)]


def _scris(s):
    return ", ".join(map(str, s))


def _start(rng, k):
    """De la ce înmulțitor pornește șirul: 1 în cam o treime din cazuri, altfel m în 2..20 (ca să se vadă că
    ciclul continuă), fără pornirile care repetă exact șirul de la k × 1 (m = 10, 19; la tablele lui 3 și 6, m = 4, 7, 10...)."""
    if rng.random() < 0.34:
        return 1
    ciclu = 3 if k in (3, 6) else 9
    while True:
        m = rng.randint(2, 20)
        if m % ciclu != 1 % ciclu:
            return m


def _sir_tabla(k, m):
    enunt = (f"Tabla lui {k} pe cerc: sumele cifrelor de la {k} × 1 la {k} × 9" if m == 1
             else f"Tabla lui {k} pe cerc, de la {k} × {m} la {k} × {m + 8}: sumele cifrelor")
    return {"enunt": enunt, "raspuns": f"{_scris(sir(k, m))} ({FORMA[k]})"}


def _punct(k, n):
    return {"enunt": f"Pe ce punct al cercului cade {k} × {n}?", "raspuns": f"{_radacina(k * n)} ({k * n})"}


@concept("2.13")
def ex_2_13(nivel, rng, i=0):
    """Șabloanele tablelor pe cercul celor nouă puncte și pătratul vedic.

    Răspunsurile sunt șiruri de sume ale cifrelor (cu forma desenului) sau o cifră (cu produsul alături);
    enunțurile au cuvinte, deci testul general nu le evaluează: le verifică testul conceptului.
    Ușor (tablele lui 2 și 3), pe rând (i % 2): pe ce punct cade k × n, k în {2, 3},
          n în 11..49; șirul tablei lui k pe cerc, k în {2, 3} (3 mai rar), pornit de la k × 1 sau de la k × m
          (m în 2..20, fără pornirile care dau exact șirul de la k × 1). Tabla lui 9 nu intră: răspunsul
          ar fi mereu 9; ea stă în exemplele fișei.
    Mediu (tablele lui 4..8), pe rând (i % 2): șirul tablei lui k, k în 4..8, pornit ca la ușor;
          pe ce punct cade k × n, k în 4..8, n în 11..49.
    Greu (pătratul vedic), pe rând (i % 3): rândul sau coloana k din pătratul vedic (k în 1..8) ori una
          din cele două diagonale; pe rândul k (k în 2, 4, 5, 7, 8), în ce coloană e cifra d (d în 1..8,
          răspuns unic); tabla unui număr de două cifre pe cerc (11..44, fără multiplii lui 10 și ai lui 9),
          care are desenul tablei sumei lui de cifre.
    Oral: pe ce punct cade k × n, k și n în 2..9 (un fapt din tabla înmulțirii), cu k ≤ n și k × n cel puțin 10.
    """
    if nivel == "oral":
        while True:
            k, n = sorted((rng.randint(2, 9), rng.randint(2, 9)))
            if k * n >= 10:
                return _punct(k, n)
    if nivel == "usor":
        if i % 2 == 0:
            k = rng.choice((2, 3))
            return _punct(k, rng.randint(11, 49))
        k = 3 if rng.random() < 0.34 else 2
        return _sir_tabla(k, _start(rng, k))
    if nivel == "mediu":
        k = rng.randint(4, 8)
        if i % 2 == 0:
            return _sir_tabla(k, _start(rng, k))
        return _punct(k, rng.randint(11, 49))
    familie = i % 3
    if familie == 0:
        alegere = rng.randint(1, 18)
        if alegere <= 8:
            return {"enunt": f"Rândul {alegere} din pătratul vedic", "raspuns": _scris(sir(alegere))}
        if alegere <= 16:
            k = alegere - 8
            return {"enunt": f"Coloana {k} din pătratul vedic",
                    "raspuns": f"{_scris(sir(k))} (la fel ca rândul {k})"}
        if alegere == 17:
            return {"enunt": "Diagonala pătratului vedic, de la 1 × 1 la 9 × 9",
                    "raspuns": _scris(_radacina(n * n) for n in range(1, 10))}
        return {"enunt": "Cealaltă diagonală a pătratului vedic, de la 1 × 9 la 9 × 1",
                "raspuns": _scris(_radacina(n * (10 - n)) for n in range(1, 10))}
    if familie == 1:
        k, d = rng.choice((2, 4, 5, 7, 8)), rng.randint(1, 8)
        n = next(c for c in range(1, 10) if _radacina(k * c) == d)
        return {"enunt": f"Pe rândul {k} al pătratului vedic, în ce coloană e cifra {d}?",
                "raspuns": f"{n} ({k} × {n} face {k * n})"}
    while True:
        k = rng.randint(11, 44)
        if k % 10 and k % 9:
            break
    r = _radacina(k)
    return {"enunt": f"Tabla lui {k} pe cerc: sumele cifrelor de la {k} × 1 la {k} × 9",
            "raspuns": f"{_scris(sir(k))} (ca tabla lui {r}: {FORMA_SCURT[r]})"}
