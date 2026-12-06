"""1.05 - Dublarea și înjumătățirea: dublezi și înjumătățești pe bucăți, de la stânga; ×4 și ×8 sunt dubluri repetate."""
from nucleu import concept, _fara_zero_final


def _par_fara_zero_final(rng, lo, hi):
    """Un număr par în [lo, hi] care nu se termină în 0."""
    while True:
        a = rng.randint(lo, hi)
        if a % 2 == 0 and a % 10 != 0:
            return a


@concept("1.05")
def ex_1_05(nivel, rng, i=0):
    """Proporțional: dublul, jumătatea, ×4 și ÷4 (de două ori), ×8 și ÷8 (de trei ori).

    Ușor: pe rând (i % 2): dublul lui a (13..99, fără 0 final); jumătatea lui a par (20..198, fără 0 final).
    Mediu: pe rând (i % 2): dublul lui a (101..999, fără 0 final); jumătatea lui a par (102..998, fără 0 final).
    Greu: patru familii, pe rând (i % 4): a × 4 și a × 8 cu a în 13..99 fără 0 final;
          a ÷ 4 și a ÷ 8 exacte, cu câtul în 13..99 fără 0 final.
    Oral: dublul lui a, a în 11..50 fără 0 final.
    """
    if nivel == "oral":
        a = _fara_zero_final(rng, 11, 50)
        return {"enunt": f"Dublul lui {a}", "raspuns": str(2 * a)}
    if nivel in ("usor", "mediu"):
        if i % 2 == 0:
            a = _fara_zero_final(rng, 13, 99) if nivel == "usor" else _fara_zero_final(rng, 101, 999)
            return {"enunt": f"Dublul lui {a}", "raspuns": str(2 * a)}
        a = _par_fara_zero_final(rng, 20, 198) if nivel == "usor" else _par_fara_zero_final(rng, 102, 998)
        return {"enunt": f"Jumătatea lui {a}", "raspuns": str(a // 2)}
    familie = i % 4
    q = _fara_zero_final(rng, 13, 99)
    if familie == 0:
        return {"enunt": f"{q} × 4", "raspuns": str(4 * q)}
    if familie == 1:
        return {"enunt": f"{q} × 8", "raspuns": str(8 * q)}
    if familie == 2:
        return {"enunt": f"{4 * q} ÷ 4", "raspuns": str(q)}
    return {"enunt": f"{8 * q} ÷ 8", "raspuns": str(q)}
