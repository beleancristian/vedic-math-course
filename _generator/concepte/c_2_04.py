"""2.04 - Înmulțirea cu 12-19: fiecare cifră ori a doua cifră a înmulțitorului, plus vecinul din dreapta, citit de la stânga."""
from nucleu import concept, _fara_zero_final


def _pentru_2_06(x, y):
    """Adevărat dacă x × y (ambele de două cifre) are aceleași zeci și unitățile fac 10 (fișa 2.06 e mai scurtă)."""
    return x // 10 == y // 10 and x % 10 + y % 10 == 10


def _doua_cifre(rng, lo, hi):
    """Un număr în [lo, hi], fără 0 final și diferit de 11 (înmulțirea cu 11 are fișa ei, 2.02)."""
    while True:
        a = _fara_zero_final(rng, lo, hi)
        if a != 11:
            return a


@concept("2.04")
def ex_2_04(nivel, rng, i=0):
    """×1d: prima cifră | fiecare cifră ori d plus vecinul din dreapta | ultima cifră ori d; se strâng de la stânga
    cu „ce am, ori 10, plus bucata nouă”.

    Ușor: ab × 12, ab în 12..99, fără 0 final și fără 11.
    Mediu: ab × m, m în 13..19, ab în 12..99, fără 0 final și fără 11; fără perechile pentru 2.06 (13 × 17, 15 × 15).
    Greu: abc × m, m în 13..19, abc în 101..999, fără 0 final.
    Oral: ab × 12, ab în 12..49, fără 0 final și fără 11.
    """
    def ex(a, m):
        return {"enunt": f"{a} × {m}", "raspuns": str(a * m)}
    if nivel == "usor":
        return ex(_doua_cifre(rng, 12, 99), 12)
    if nivel == "oral":
        return ex(_doua_cifre(rng, 12, 49), 12)
    if nivel == "mediu":
        while True:
            a, m = _doua_cifre(rng, 12, 99), rng.randint(13, 19)
            if not _pentru_2_06(a, m):
                return ex(a, m)
    return ex(_fara_zero_final(rng, 101, 999), rng.randint(13, 19))
