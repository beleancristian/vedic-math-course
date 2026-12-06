"""1.02 - Diferența până la zece și multiplii lui zece: orice număr e „cu atât sub" sau „cu atât peste" un număr rotund."""
from nucleu import concept, _fara_zero_final


def _sub(a, pas):
    """Numărul rotund următor (multiplu de ``pas``) și cât îi lipsește lui ``a`` până la el."""
    sus = (a // pas + 1) * pas
    return sus, sus - a


def _cel_mai_aproape(a, pas):
    """Numărul rotund cel mai apropiat și descrierea „cu d sub / peste"; ``a`` nu e la mijloc."""
    jos, sus = (a // pas) * pas, (a // pas + 1) * pas
    if a - jos < sus - a:
        return jos, f"{a} e cu {a - jos} peste {jos}"
    return sus, f"{a} e cu {sus - a} sub {sus}"


@concept("1.02")
def ex_1_02(nivel, rng, i=0):
    """Prin deficiență: cât îi lipsește unui număr până la zecea, suta sau mia vecină și cât trece peste cea dinainte.

    Ușor: a în 11..99 fără 0 final; pe rând (i % 2): cât îi lipsește până la zecea următoare;
          cu cât e mai mare decât zecea dinainte.
    Mediu: trei familii, pe rând (i % 3): cât îi lipsește lui a (101..999, fără 0 final) până la suta următoare;
           de ce sută e mai aproape a (101..999, fără 0 final, ultimele două cifre diferite de 50) și cu cât;
           adunare completând întâi zecea: a + b, a în 17..89 cu unitățile 7, 8 sau 9, b în 12..89 fără 0 final,
           cu trecere peste zece la unități.
    Greu: trei familii, pe rând (i % 3): cât îi lipsește lui a (1001..9999, fără 0 final) până la mia următoare;
          de ce mie e mai aproape a (1001..9999, fără 0 final, ultimele trei cifre diferite de 500) și cu cât;
          adunare completând întâi suta: a + b, a în 191..899 cu ultimele două cifre în 91..99, b în 12..89
          fără 0 final și mai mare decât ce îi lipsește lui a până la sută.
    Oral: de ce zece e mai aproape a (11..99, unitățile diferite de 0 și de 5) și cu cât.
    """
    if nivel == "usor":
        a = _fara_zero_final(rng, 11, 99)
        if i % 2 == 0:
            sus, d = _sub(a, 10)
            return {"enunt": f"Cât îi lipsește lui {a} până la zecea următoare?", "raspuns": f"{d} ({a} e cu {d} sub {sus})"}
        jos = a // 10 * 10
        return {"enunt": f"Cu cât e {a} mai mare decât zecea dinainte?", "raspuns": f"{a - jos} ({a} e cu {a - jos} peste {jos})"}
    if nivel == "oral":
        while True:
            a = _fara_zero_final(rng, 11, 99)
            if a % 10 != 5:
                break
        r, text = _cel_mai_aproape(a, 10)
        return {"enunt": f"{a} e aproape de ce zece? Cu cât?", "raspuns": f"{r} ({text})"}
    pas, lo, hi, cuvant = (100, 101, 999, "suta") if nivel == "mediu" else (1000, 1001, 9999, "mia")
    familie = i % 3
    if familie == 0:
        a = _fara_zero_final(rng, lo, hi)
        sus, d = _sub(a, pas)
        return {"enunt": f"Cât îi lipsește lui {a} până la {cuvant} următoare?", "raspuns": f"{d} ({a} e cu {d} sub {sus})"}
    if familie == 1:
        while True:
            a = _fara_zero_final(rng, lo, hi)
            if a % pas != pas // 2:
                break
        r, text = _cel_mai_aproape(a, pas)
        nume = "sută" if nivel == "mediu" else "mie"
        return {"enunt": f"De ce {nume} e mai aproape {a}? Cu cât?", "raspuns": f"{r} ({text})"}
    if nivel == "mediu":
        while True:
            a = rng.randint(1, 8) * 10 + rng.randint(7, 9)
            b = _fara_zero_final(rng, 12, 89)
            if a % 10 + b % 10 >= 10:
                break
        d = 10 - a % 10
        return {"enunt": f"Adună completând întâi zecea: {a} + {b}",
                "raspuns": f"{a + b} ({a} + {d} face {a + d}, mai rămân {b - d})"}
    while True:
        a = rng.randint(1, 8) * 100 + rng.randint(91, 99)
        b = _fara_zero_final(rng, 12, 89)
        d = 100 - a % 100
        if b > d:
            break
    return {"enunt": f"Adună completând întâi suta: {a} + {b}",
            "raspuns": f"{a + b} ({a} + {d} face {a + d}, mai rămân {b - d})"}
