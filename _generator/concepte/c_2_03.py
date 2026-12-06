"""2.03 - Înmulțirea cu 9, 99, 999 și cu numere terminate în 9: cu unul mai puțin, apoi complementul."""
from nucleu import concept, _fara_zero_final


@concept("2.03")
def ex_2_03(nivel, rng, i=0):
    """Cu unul mai puțin decât cel precedent + Toate din 9 și ultimul din 10; pentru 19, 29, 39, 49: ×20 (30, 40, 50) minus o dată.

    Ușor: ab × 9, ab în 11..99, fără 0 final (ab × 10 − ab).
    Mediu: ab × 99, ab în 11..99, fără 0 final (ab − 1 | complementul lui ab față de 100).
    Greu: trei familii, pe rând (i % 3): abc × 999 (abc în 101..999, fără 0 final);
          mai puține cifre decât nouari: ab × 999 (ab în 11..99) sau a × 99 (a în 2..9), fără 0 final, cam o treime a × 99;
          ab × m cu m în {19, 29, 39, 49} și ab în 12..59, fără 0 final.
    Oral: ab × 99, ab în 71..98, fără 0 final.
    """
    def ex(a, m):
        return {"enunt": f"{a} × {m}", "raspuns": str(a * m)}
    if nivel == "usor":
        return ex(_fara_zero_final(rng, 11, 99), 9)
    if nivel == "mediu":
        return ex(_fara_zero_final(rng, 11, 99), 99)
    if nivel == "oral":
        return ex(_fara_zero_final(rng, 71, 98), 99)
    familie = i % 3
    if familie == 0:
        return ex(_fara_zero_final(rng, 101, 999), 999)
    if familie == 1:
        if rng.random() < 1 / 3:
            return ex(rng.randint(2, 9), 99)
        return ex(_fara_zero_final(rng, 11, 99), 999)
    return ex(_fara_zero_final(rng, 12, 59), rng.choice((19, 29, 39, 49)))
