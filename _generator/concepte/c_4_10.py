"""4.10 - Cuburile numerelor apropiate de bază și rădăcina cubică a cuburilor perfecte."""
from nucleu import _fara_zero_final, concept

# Ultima cifră a cubului -> ultima cifră a rădăcinii (fiecare cifră apare o singură dată).
RADACINA_ULTIMEI_CIFRE = {0: 0, 1: 1, 2: 8, 3: 7, 4: 4, 5: 5, 6: 6, 7: 3, 8: 2, 9: 9}
TABEL = list(range(2, 10)) + list(range(10, 100, 10))  # cuburile 2..9 și ale zecilor rotunde


def _cub(n):
    return {"enunt": f"{n}³", "raspuns": str(n ** 3)}


def _radical(n):
    return {"enunt": f"∛{n ** 3}", "raspuns": str(n)}


@concept("4.10")
def ex_4_10(nivel, rng, i=0):
    """Cuburi pe bază și rădăcini cubice ale cuburilor perfecte.

    Ușor: trei familii, pe rând (i % 3): cubul lui a (a în 2..9 sau zece rotundă 10..90);
          ultima cifră a lui n³ (n în 11..99, fără 0 final); ∛ din cubul lui a (același tabel).
    Mediu: pe rând (i % 3): de două ori ∛ din n³ (n în 11..39, fără 0 final),
           o dată cubul unui număr peste bază (101..106 pe baza 100 sau 1001..1006 pe baza 1000).
    Greu: pe rând (i % 3): de două ori ∛ din n³ (n în 41..99, fără 0 final),
          o dată cubul unui număr sub bază, cu cifre cu bară (94..99 sau 994..999).
    Oral: pe rând (i % 2): a³ cu a în 1..10; „un cub se termină în k: în ce se termină rădăcina?" (k în 1..9).
    Răspunsul: cubul sau rădăcina (la ultima cifră, cifra).
    """
    if nivel == "oral":
        if i % 2 == 0:
            return _cub(rng.randint(1, 10))
        k = rng.randint(1, 9)
        return {"enunt": f"Un cub se termină în {k}. În ce cifră se termină rădăcina lui cubică?",
                "raspuns": str(RADACINA_ULTIMEI_CIFRE[k])}
    if nivel == "usor":
        familie = i % 3
        if familie == 0:
            return _cub(rng.choice(TABEL))
        if familie == 1:
            n = _fara_zero_final(rng, 11, 99)
            return {"enunt": f"Cu ce cifră se termină {n}³?", "raspuns": str(n ** 3 % 10)}
        return _radical(rng.choice(TABEL))
    if i % 3 < 2:
        lo, hi = (11, 39) if nivel == "mediu" else (41, 99)
        return _radical(_fara_zero_final(rng, lo, hi))
    if nivel == "mediu":
        d = rng.randint(1, 6)
        return _cub(rng.choice((100, 1000)) + d)
    d = rng.randint(1, 6)
    return _cub(rng.choice((100, 1000)) - d)
