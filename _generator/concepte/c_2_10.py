"""2.10 - Vertical și încrucișat la trei cifre: 3 × 2 cu înmulțitorul mobil (patru pași) și 3 × 3 (cinci pași)."""
from nucleu import concept


def _cifre(n):
    return [int(x) for x in str(n)]


def bucati(x, y):
    """Bucățile produsului x × y, de la stânga la dreapta: suma produselor de cifre care dau aceeași poziție.

    123 × 12 -> [1, 4, 7, 6]; 234 × 321 -> [6, 13, 20, 11, 4].
    """
    a, b = _cifre(x), _cifre(y)
    out = [0] * (len(a) + len(b) - 1)
    for i, da in enumerate(a):
        for j, db in enumerate(b):
            out[i + j] += da * db
    return out


def _trei_cifre(rng, lo=1, hi=9):
    return int("".join(str(rng.randint(lo, hi)) for _ in range(3)))


@concept("2.10")
def ex_2_10(nivel, rng, i=0):
    """Vertical și încrucișat la trei cifre, de la stânga la dreapta („ce am, ori 10, plus bucata nouă").

    Ușor: abc × 1d, d ales întâi în 2..4 (12, 13, 14 cam în părți egale), cifrele lui abc în 1..4,
          fără niciun transport (fiecare bucată cel mult 9).
    Mediu: 3 cifre × 2 cifre, cifre 1..9, cel puțin un transport; pe rând (i % 2) abc × de și de × abc
           (pe abac modulul R le face pe amândouă); înmulțitorul de două cifre nu e 11.
    Greu: abc × def, cifre 1..9; fără perechile cu ambii factori în 991..999 (2.05).
    Oral: abc × 12, fără niciun transport.
    Nicăieri factorul 111 (are fișa 2.02) și nicăieri cifra 0 (pe abac e caz separat; în fișă apare în exemplele lucrate).
    """
    def ex(x, y):
        return {"enunt": f"{x} × {y}", "raspuns": str(x * y)}
    if nivel in ("usor", "oral"):
        m = 10 + (rng.randint(2, 4) if nivel == "usor" else 2)
        while True:
            abc = _trei_cifre(rng, 1, 4)
            if abc != 111 and max(bucati(abc, m)[1:]) <= 9:
                return ex(abc, m)
    if nivel == "mediu":
        while True:
            abc = _trei_cifre(rng)
            de = 10 * rng.randint(1, 9) + rng.randint(1, 9)
            if de != 11 and abc != 111 and max(bucati(abc, de)[1:]) >= 10:
                return ex(abc, de) if i % 2 == 0 else ex(de, abc)
    while True:
        x, y = _trei_cifre(rng), _trei_cifre(rng)
        if 111 not in (x, y) and not (x >= 991 and y >= 991):
            return ex(x, y)
