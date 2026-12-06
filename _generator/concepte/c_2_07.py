"""2.07 - Pătratul numerelor terminate în 5: partea din față ori următoarea ei, apoi lipești 25."""
from nucleu import concept


@concept("2.07")
def ex_2_07(nivel, rng, i=0):
    """Pătratul unui număr terminat în 5: a5² = a × (a + 1) | 25.

    Ușor: trei familii, alese la întâmplare (cam 40% pătrate, 30% întrebări inverse, 30% partea din față):
          a5², a în 1..9; „ce număr terminat în 5 are pătratul ...?", a în 1..9;
          „partea din față la a5²” (a × (a + 1)), a în 1..12.
    Mediu: trei familii, pe rând (i % 3): ab5², ab în 10..20; întrebarea inversă pentru ab în 21..30
           (alt interval, ca un pătrat și inversul lui să nu stea în același bloc);
           a50², a în 0..9 (50² până la 950²: pătratul lui a5 cu două zerouri).
    Greu: pe rând (i % 3): de două ori ab5², ab în 20..99; o dată pătratul unui număr cu ,5 (a,5², a în 1..19).
    Oral: pe rând (i % 2): a5², a în 1..9; întrebarea inversă, a în 1..9.
    """
    if nivel == "oral":
        a = rng.randint(1, 9)
        return _patrat(a) if i % 2 == 0 else _invers(a)
    if nivel == "usor":
        r = rng.random()
        if r < 0.4:
            return _patrat(rng.randint(1, 9))
        if r < 0.7:
            return _invers(rng.randint(1, 9))
        a = rng.randint(1, 12)
        return {"enunt": f"Partea din față la {10 * a + 5}²", "raspuns": f"{a * (a + 1)} ({a} × {a + 1})"}
    if nivel == "mediu":
        if i % 3 == 0:
            return _patrat(rng.randint(10, 20))
        if i % 3 == 1:
            return _invers(rng.randint(21, 30))
        a = rng.randint(0, 9)
        n = 100 * a + 50
        return {"enunt": f"{n}²", "raspuns": str(n * n)}
    if i % 3 < 2:
        return _patrat(rng.randint(20, 99))
    a = rng.randint(1, 19)
    return {"enunt": f"{a},5²", "raspuns": f"{a * (a + 1)},25"}


def _patrat(a):
    n = 10 * a + 5
    return {"enunt": f"{n}²", "raspuns": str(n * n)}


def _invers(a):
    n = 10 * a + 5
    return {"enunt": f"Ce număr terminat în 5 are pătratul {n * n}?", "raspuns": str(n)}
