"""2.15 - Proporțional și numere deghizate: dublezi un factor, înjumătățești celălalt, până apare perechea ușoară."""
from nucleu import concept


def _par_fara_zero_final(rng, lo, hi):
    """Un număr par în [lo, hi] care nu se termină în 0."""
    while True:
        a = rng.randint(lo, hi)
        if a % 2 == 0 and a % 10:
            return a


def _ordine(rng, x, y):
    return (x, y) if rng.random() < 0.5 else (y, x)


@concept("2.15")
def ex_2_15(nivel, rng, i=0):
    """Același produs, altă pereche: 35 × 18 = 70 × 9; 125 × 24 = 1000 × 3; 75 × 28 = 300 × 7.

    Ușor: f × b, f în {5, 15, 25, 35, 45}, b par în 12..48 fără 0 final (factorii în orice ordine).
    Mediu: pe rând (i % 2): 125 × 8k, k în 1..19 fără 5, 10, 15 (8k fără 0 final); 25 × 4k, 4k în 12..96 fără 0 final
           (factorii în orice ordine).
    Greu: trei familii, pe rând (i % 3), fără virgulă (zecimalele vin în Y; decizia lui Cristian,
          22 septembrie 2026): 75 × 4k (300 × k); 175 × 4k sau 225 × 4k (700 × k, 900 × k),
          cu 4k în 12..96 fără 0 final; 375, 625 sau 875 × 8k (3000, 5000, 7000 × k), k în 1..12
          fără 5 și 10. Factorii în orice ordine.
    Oral: 5 × b, b par în 12..98 fără 0 final.
    Răspunsul: produsul, cu perechea ușoară în paranteză.
    """
    if nivel == "oral":
        b = _par_fara_zero_final(rng, 12, 98)
        return {"enunt": f"5 × {b}", "raspuns": f"{5 * b} (10 × {b // 2})"}
    if nivel == "usor":
        f, b = rng.choice((5, 15, 25, 35, 45)), _par_fara_zero_final(rng, 12, 48)
        x, y = _ordine(rng, f, b)
        return {"enunt": f"{x} × {y}", "raspuns": f"{f * b} ({2 * f} × {b // 2})"}
    if nivel == "mediu":
        if i % 2 == 0:
            k = rng.choice([k for k in range(1, 20) if k % 5])
            x, y = _ordine(rng, 125, 8 * k)
            return {"enunt": f"{x} × {y}", "raspuns": f"{1000 * k} (1000 × {k})"}
        b = _par_fara_zero_final(rng, 12, 96)
        while b % 4:
            b = _par_fara_zero_final(rng, 12, 96)
        x, y = _ordine(rng, 25, b)
        return {"enunt": f"{x} × {y}", "raspuns": f"{25 * b} (100 × {b // 4})"}
    familie = i % 3
    if familie == 2:
        f = rng.choice((375, 625, 875))
        k = rng.choice([k for k in range(1, 13) if k % 5])
        x, y = _ordine(rng, f, 8 * k)
        return {"enunt": f"{x} × {y}", "raspuns": f"{f * 8 * k} ({f * 8} × {k})"}
    f = 75 if familie == 0 else rng.choice((175, 225))
    b = rng.choice([b for b in range(12, 97, 4) if b % 10])
    x, y = _ordine(rng, f, b)
    return {"enunt": f"{x} × {y}", "raspuns": f"{f * b} ({f * 4} × {b // 4})"}
