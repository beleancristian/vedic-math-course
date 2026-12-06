"""3.08 - Regulile de divizibilitate: spui dinainte dacă împărțirea iese exact și ce rest rămâne la 9 și la 11."""
from nucleu import _radacina, concept

# Ordinea „da" / „nu" într-un bloc de zece: cinci și cinci, fără să alterneze regulat
# (un șir da, nu, da, nu i-ar învăța pe copii să ghicească după poziție).
_TIPAR = (1, 0, 0, 1, 1, 0, 1, 0, 0, 1)


def suma_alternanta(n):
    """Cifrele cu semne alternante, începând cu + la unități: 1364 -> 4 − 6 + 3 − 1 = 0."""
    return sum(int(c) * (1 if j % 2 == 0 else -1) for j, c in enumerate(reversed(str(n))))


def _semn(x):
    """Număr întreg scris cu minusul din fișe (−4)."""
    return f"−{-x}" if x < 0 else str(x)


def _alege(rng, lo, hi, conditie):
    while True:
        a = rng.randint(lo, hi)
        if conditie(a):
            return a


def _da_nu(rng, d, vrea_da):
    """Un număr și răspunsul pentru „Se împarte a la d?", cu motivul scris după regulă.

    La „nu" se aleg de cele mai multe ori capcanele care seamănă cu „da":
    la 9, numere care se împart la 3; la 4, numere pare; la 8, numere care se împart la 4;
    la 6 și la 12, numere care trec una din cele două condiții.
    """
    if d in (2, 5, 10):
        a = _alege(rng, 100, 9999, lambda x: (x % d == 0) == vrea_da)
        return a, f"{'da' if vrea_da else 'nu'} (ultima cifră e {a % 10})"
    if d in (3, 9):
        lo, hi = (100, 9999)
        if vrea_da:
            a = _alege(rng, lo, hi, lambda x: x % d == 0)
        elif d == 9 and rng.random() < 0.5:
            a = _alege(rng, lo, hi, lambda x: x % 3 == 0 and x % 9)
        else:
            a = _alege(rng, lo, hi, lambda x: x % d)
        return a, f"{'da' if vrea_da else 'nu'} (suma cifrelor dă {_radacina(a)})"
    if d == 4:
        a = _alege(rng, 100, 9999, (lambda x: x % 4 == 0) if vrea_da else (lambda x: x % 4 == 2))
        return a, f"{'da' if vrea_da else 'nu'} (ultimele două cifre: {a % 100:02d})"
    if d == 8:
        a = _alege(rng, 1000, 99999, (lambda x: x % 8 == 0) if vrea_da else (lambda x: x % 8 == 4))
        return a, f"{'da' if vrea_da else 'nu'} (ultimele trei cifre: {a % 1000:03d})"
    if d == 11:
        a = _alege(rng, 1000, 99999, lambda x: (x % 11 == 0) == vrea_da)
        return a, f"{'da' if vrea_da else 'nu'} (suma alternantă {_semn(suma_alternanta(a))})"
    if d == 6:
        if vrea_da:
            a = _alege(rng, 100, 9999, lambda x: x % 6 == 0)
            return a, f"da (e par și suma cifrelor dă {_radacina(a)})"
        if rng.random() < 0.5:
            a = _alege(rng, 100, 9999, lambda x: x % 2 == 0 and x % 3)
            return a, f"nu (e par, dar suma cifrelor dă {_radacina(a)})"
        a = _alege(rng, 100, 9999, lambda x: x % 2 and x % 3 == 0)
        return a, "nu (e impar)"
    # d == 12: la 4 și la 3
    if vrea_da:
        return _alege(rng, 100, 9999, lambda x: x % 12 == 0), "da (se împarte la 4 și la 3)"
    if rng.random() < 0.5:
        return _alege(rng, 100, 9999, lambda x: x % 6 == 0 and x % 4), "nu (nu se împarte la 4)"
    return _alege(rng, 100, 9999, lambda x: x % 4 == 0 and x % 3), "nu (nu se împarte la 3)"


def _cifra_lipsa_11(rng):
    """Un număr de 4-5 cifre cu o cifră lipsă (nu prima) și singura cifră care îl face divizibil cu 11."""
    while True:
        c = [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(rng.randint(3, 4))]
        poz = rng.randint(1, len(c) - 1)
        potrivite = [d for d in range(10)
                     if int("".join(str(d) if j == poz else str(x) for j, x in enumerate(c))) % 11 == 0]
        if len(potrivite) == 1:
            scris = "".join("_" if j == poz else str(x) for j, x in enumerate(c))
            return scris, potrivite[0]


@concept("3.08")
def ex_3_08(nivel, rng, i=0):
    """Regulile de divizibilitate și restul la 9 și la 11 fără împărțire.

    Ușor: „Se împarte a la d?", d ales din 2, 5, 10, 3, 9; a în 100..9999.
    Mediu: la fel, cu d ales din 4, 8, 11, 6, 12 (a în 100..9999; la 8 și la 11, a în 1000..99999).
    Greu: trei familii, pe rând (i % 3): restul lui a la 9 (a în 1000..999999);
          restul lui a la 11 (a în 100..99999); cifra lipsă (nu prima) dintr-un număr de 4-5 cifre,
          ca numărul să se împartă la 11 (se păstrează doar numerele cu o singură cifră potrivită).
    Oral: „Se împarte a la 3 / la 9?", a în 12..999.
    La întrebările da / nu, blocul de zece are cinci „da" și cinci „nu" (_TIPAR), iar „nu"-urile
    sunt de cele mai multe ori capcane (la 9 un multiplu de 3, la 4 un număr par etc.).
    Răspunsul: „da" / „nu" cu motivul după regulă; restul; cifra lipsă.
    """
    if nivel == "greu":
        familie = i % 3
        if familie == 0:
            a = rng.randint(1000, 999999)
            return {"enunt": f"Restul împărțirii lui {a} la 9, fără să împarți", "raspuns": str(a % 9)}
        if familie == 1:
            a = rng.randint(100, 99999)
            return {"enunt": f"Restul împărțirii lui {a} la 11, fără să împarți", "raspuns": str(a % 11)}
        scris, d = _cifra_lipsa_11(rng)
        return {"enunt": f"În {scris} lipsește o cifră. Care, ca numărul să se împartă la 11?", "raspuns": str(d)}
    vrea_da = bool(_TIPAR[i % 10])
    if nivel == "oral":
        d = rng.choice((3, 9))
        if vrea_da:
            a = _alege(rng, 12, 999, lambda x: x % d == 0)
        elif d == 9 and rng.random() < 0.5:
            a = _alege(rng, 12, 999, lambda x: x % 3 == 0 and x % 9)
        else:
            a = _alege(rng, 12, 999, lambda x: x % d)
        return {"enunt": f"Se împarte {a} la {d}?",
                "raspuns": f"{'da' if vrea_da else 'nu'} (suma cifrelor dă {_radacina(a)})"}
    d = rng.choice((2, 5, 10, 3, 9) if nivel == "usor" else (4, 8, 11, 6, 12))
    a, raspuns = _da_nu(rng, d, vrea_da)
    return {"enunt": f"Se împarte {a} la {d}?", "raspuns": raspuns}
