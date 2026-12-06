"""1.09 - Înmulțirea și împărțirea cu 10, 100, 1000: cifrele rămân aceleași, doar își schimbă locul."""
from decimal import Decimal

from nucleu import concept, _fara_zero_final

PUTERI = (10, 100, 1000)


def _scrie(x):
    """Un număr zecimal exact, scris ca în fișe: virgulă, fără zerouri inutile (4,70 -> 4,7; 470,0 -> 470)."""
    x = Decimal(x).normalize()
    s = format(x, "f")
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",")


def _zecimal(rng):
    """Un număr cu una sau două zecimale, fără 0 la final: 4,7; 0,35; 12,06; 3,8."""
    if rng.random() < 0.5:
        return Decimal(_fara_zero_final(rng, 1, 999)) / 10
    return Decimal(_fara_zero_final(rng, 1, 9999)) / 100


@concept("1.09")
def ex_1_09(nivel, rng, i=0):
    """Mutarea pe tije: × 10, 100, 1000 mută cifrele spre stânga; ÷ le mută spre dreapta.

    Ușor: a × p, a în 2..99 și p în {10, 100, 1000}, pe rând (i % 3).
    Mediu: n ÷ p exact, pe rând (i % 3) p = 10, 100, 1000; n = a × p cu a în 2..999, iar cam o treime
           din a se termină în 0 (4700 ÷ 10: se taie un singur zero, celălalt rămâne).
    Greu: trei familii, pe rând (i % 3): d × p cu d zecimal (o zecimală: 0,1..99,9; două zecimale: 0,01..99,99;
          fără 0 final), p în {10, 100, 1000}; n ÷ p cu n în 1..9999, p în {10, 100, 1000} și n care nu se împarte
          exact la p (rezultat zecimal: 470 ÷ 1000, 38 ÷ 100); d ÷ 10 sau d ÷ 100 cu d zecimal cu o zecimală.
    Oral: pe rând (i % 3): a × 10; a × 100; a0 ÷ 10; a în 2..99.
    Răspunsul se scrie exact, cu virgulă (0,47; 3,5; 470).
    """
    if nivel == "oral":
        a = rng.randint(2, 99)
        familie = i % 3
        if familie == 0:
            return {"enunt": f"{a} × 10", "raspuns": str(a * 10)}
        if familie == 1:
            return {"enunt": f"{a} × 100", "raspuns": str(a * 100)}
        return {"enunt": f"{a * 10} ÷ 10", "raspuns": str(a)}
    p = PUTERI[i % 3]
    if nivel == "usor":
        a = rng.randint(2, 99)
        return {"enunt": f"{a} × {p}", "raspuns": str(a * p)}
    if nivel == "mediu":
        a = rng.randint(2, 99) * 10 if rng.random() < 0.33 else rng.randint(2, 999)
        return {"enunt": f"{a * p} ÷ {p}", "raspuns": str(a)}
    familie = i % 3
    q = rng.choice(PUTERI)
    if familie == 0:
        d = _zecimal(rng)
        return {"enunt": f"{_scrie(d)} × {q}", "raspuns": _scrie(d * q)}
    if familie == 1:
        n = rng.randint(1, 9999)
        while n % q == 0:
            n = rng.randint(1, 9999)
        return {"enunt": f"{n} ÷ {q}", "raspuns": _scrie(Decimal(n) / q)}
    d = Decimal(_fara_zero_final(rng, 1, 999)) / 10
    q = rng.choice((10, 100))
    return {"enunt": f"{_scrie(d)} ÷ {q}", "raspuns": _scrie(d / q)}
