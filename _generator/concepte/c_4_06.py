"""4.06 - Pătratul numerelor apropiate de 50: 25 plus sau minus cât e de departe de 50, apoi pătratul acelei distanțe."""
from nucleu import concept


def _patrat(n):
    return {"enunt": f"{n}²", "raspuns": str(n * n)}


def _langa(rng, centru, dmin, dmax):
    """Un număr centru ± d, cu d în dmin..dmax, de oricare parte, care nu se termină în 0."""
    while True:
        n = centru + rng.choice((-1, 1)) * rng.randint(dmin, dmax)
        if n % 10:
            return n


@concept("4.06")
def ex_4_06(nivel, rng, i=0):
    """Pătratul numerelor apropiate de 50 (și, cu aceeași regulă, de 500 și de 5).

    Ușor: două familii, pe rând (i % 2): 41..59 fără 50 (distanța 1..9, fără transport);
          aproape de 500: 491..509 fără 500 (250 ± distanța, partea dreaptă cu trei cifre).
    Mediu: două familii, pe rând (i % 2): 31..39 și 61..69 (distanța 11..19, partea dreaptă trece de 99,
           deci transport); aproape de 500 cu distanța 11..19: 481..489 și 511..519 (fără transport).
    Greu: zecimale apropiate de 5: 3,1..6,9 fără cele cu 0 după virgulă (5,3² = 28,09; 6,4² = 40,96);
          se calculează ca 53² sau 64² și se pune virgula înainte de ultimele două cifre.
    Oral: 41..59 fără 50.
    Se exclude: 50, 500, 5 și orice număr terminat în 0 (40, 60, 490, 510, 4,0...).
    Răspunsul: pătratul (la greu, cu virgulă, exact).
    """
    if nivel == "oral":
        return _patrat(_langa(rng, 50, 1, 9))
    if nivel == "usor":
        return _patrat(_langa(rng, (50, 500)[i % 2], 1, 9))
    if nivel == "mediu":
        return _patrat(_langa(rng, (50, 500)[i % 2], 11, 19))
    n = _langa(rng, 50, 1, 19)
    p = n * n
    return {"enunt": f"{n // 10},{n % 10}²", "raspuns": f"{p // 100},{p % 100:02d}"}
