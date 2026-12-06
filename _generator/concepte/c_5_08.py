"""5.08 - Codul numeric vedic (Kaṭapayādi): fiecare consoană sanscrită e o cifră; o curiozitate, nu o unealtă de calcul."""
import unicodedata

from nucleu import concept

# Tabelul clasic, în transliterare (IAST). Citim cifrele de la stânga la dreapta, ca Tirthaji.
TABEL = {
    1: ("k", "ṭ", "p", "y"),
    2: ("kh", "ṭh", "ph", "r"),
    3: ("g", "ḍ", "b", "l"),
    4: ("gh", "ḍh", "bh", "v"),
    5: ("ṅ", "ṇ", "m", "ś"),
    6: ("c", "t", "ṣ"),
    7: ("ch", "th", "s"),
    8: ("j", "d", "h"),
    9: ("jh", "dh"),
    0: ("ñ", "n"),
}
CIFRA = {cons: cifra for cifra, lista in TABEL.items() for cons in lista}
UNITATI = sorted(CIFRA, key=len, reverse=True)
VOCALE = ("ai", "au", "ā", "ī", "ū", "ṛ", "a", "i", "u", "e", "o")
# Consoanele fără semne și fără h (pentru nivelul ușor): k p y r g b l v m c t s j d h n (nu dau cifra 9).
SIMPLE = {c: d for c, d in CIFRA.items() if len(c) == 1 and c.isascii()}
# Grupuri de consoane lipite (conjuncte); contează doar ultima consoană.
CONJUNCTE = ("gy", "ky", "ty", "dy", "my", "vy", "pr", "tr", "dr", "br", "kr", "gr", "bhr", "dv", "tv", "sv",
             "ṅk", "ṅg", "ñc", "ñj", "ṇṭ", "ṇḍ", "nt", "nd", "ndh", "mp", "mb", "mbh", "st", "sth", "ṣṭ", "śc")


def _nfc(s):
    return unicodedata.normalize("NFC", s)


def cifra_silabei(silaba):
    """Cifra unei silabe: se taie vocala de la sfârșit; din grupul de consoane contează doar ultima. Vocala singură: 0."""
    s = _nfc(silaba)
    for v in VOCALE:
        if s.endswith(v):
            s = s[: -len(v)]
            break
    else:
        raise ValueError(f"silaba nu se termină în vocală: {silaba}")
    if not s:
        return 0
    return CIFRA[_unitati(s)[-1]]


def decodeaza(cuvant):
    """„ma-ga-ra” -> „532”: cifrele silabelor, de la stânga la dreapta."""
    return "".join(str(cifra_silabei(s)) for s in cuvant.split("-"))


def _silaba(rng, cifra, simple, vocale=("a", "i", "u", "e", "o")):
    lista = [c for c, d in (SIMPLE if simple else CIFRA).items() if d == cifra]
    return rng.choice(lista) + rng.choice(vocale)


def _cuvant(rng, cifre, simple, vocale=("a", "i", "u", "e", "o")):
    c = "-".join(_silaba(rng, int(d), simple, vocale) for d in cifre)
    assert decodeaza(c) == cifre
    return c


def _numar(rng, lungime, cifre_permise=range(10)):
    """Un șir de cifre fără 0 în față."""
    primele = [d for d in cifre_permise if d]
    return str(rng.choice(primele)) + "".join(str(rng.choice(list(cifre_permise))) for _ in range(lungime - 1))


def _toate(cifra):
    return ", ".join(c + "a" for c in TABEL[cifra])


def _usor(rng):
    n = _numar(rng, 3, sorted(set(SIMPLE.values())))
    return {"enunt": f"Ce număr ascunde cuvântul {_cuvant(rng, n, True)}?", "raspuns": n}


def _decodare_mediu(rng):
    vocale = ("a", "ā", "i", "ī", "u", "e", "o")
    while True:
        n = _numar(rng, 4)
        c = _cuvant(rng, n, False, vocale)
        if any(not ch.isascii() or ch == "h" for ch in c.replace("-", "")):  # măcar o consoană cu semn sau cu h
            return {"enunt": f"Ce număr ascunde cuvântul {c}?", "raspuns": n}


def _codare(rng):
    n = _numar(rng, 4)
    exemplu = "-".join(_silaba(rng, int(d), False, ("a",)) for d in n)
    assert decodeaza(exemplu) == n
    return {"enunt": f"Scrie numărul {n} cu silabe din tabel.",
            "raspuns": f"de exemplu {exemplu} (orice silabe cu cifrele {', '.join(n)})"}


def _conjuncte(rng):
    """Cinci silabe, dintre care una sau două (nu prima) cu consoane lipite."""
    vocale = ("a", "ā", "i", "ī", "u", "e", "o")
    while True:
        n = _numar(rng, 5)
        silabe = [_silaba(rng, int(d), False, vocale) for d in n]
        lipite = 0
        for j in rng.sample(range(1, 5), rng.randint(1, 2)):
            potrivite = [g for g in CONJUNCTE if CIFRA[_unitati(g)[-1]] == int(n[j])]
            if potrivite:
                silabe[j] = rng.choice(potrivite) + rng.choice(vocale)
                lipite += 1
        c = "-".join(silabe)
        if lipite and decodeaza(c) == n:
            return {"enunt": f"Ce număr ascunde cuvântul {c}? (La consoanele lipite contează ultima.)", "raspuns": n}


def _unitati(grup):
    """Consoanele unui grup, de la stânga: „ndh” -> [„n”, „dh”]."""
    unitati, j = [], 0
    while j < len(grup):
        u = next(u for u in UNITATI if grup.startswith(u, j))
        unitati.append(u)
        j += len(u)
    return unitati


def _aritmetica(rng):
    """Două numere de două cifre scrise cu silabe, adunate sau scăzute; rezultatul în cifre și în silabe."""
    a, b = int(_numar(rng, 2)), int(_numar(rng, 2))
    if rng.random() < 0.5:
        semn, r = "+", a + b
    else:
        a, b = max(a, b), min(a, b)
        semn, r = "−", a - b
        if r < 10:
            a, b, semn, r = a, b, "+", a + b
    ca, cb = _cuvant(rng, str(a), False), _cuvant(rng, str(b), False)
    exemplu = "-".join(_silaba(rng, int(d), False, ("a",)) for d in str(r))
    assert int(decodeaza(ca)) == a and int(decodeaza(cb)) == b and int(decodeaza(exemplu)) == r
    return {"enunt": f"{ca} {semn} {cb}: cât face? Scrie rezultatul în cifre și cu silabe.",
            "raspuns": f"{r}; de exemplu {exemplu} ({a} {semn} {b} = {r})"}


def _greseala(rng):
    """Un număr de 4 cifre scris cu silabe, cu o singură silabă greșită."""
    n = _numar(rng, 4)
    silabe = [_silaba(rng, int(d), False) for d in n]
    j = rng.randrange(4)
    gresita = rng.choice([d for d in range(10) if d != int(n[j])])
    silabe[j] = _silaba(rng, gresita, False)
    c = "-".join(silabe)
    assert sum(cifra_silabei(s) != int(d) for s, d in zip(silabe, n)) == 1
    return {"enunt": f"Numărul {n} a fost scris {c}. Care silabă e greșită?",
            "raspuns": f"{silabe[j]} (dă {gresita}; pentru {n[j]} trebuia una din {_toate(int(n[j]))})"}


def _oral(rng, i):
    if i % 2 == 0:
        s = _silaba(rng, rng.randrange(10), False, ("a", "ā", "i", "u", "e", "o"))
        return {"enunt": f"Ce cifră ascunde silaba „{s}”?", "raspuns": str(cifra_silabei(s))}
    d = rng.randrange(10)
    return {"enunt": f"Spune o silabă pentru cifra {d}.", "raspuns": f"oricare din {_toate(d)} (cu orice vocală)"}


@concept("5.08")
def ex_5_08(nivel, rng, i=0):
    """Codul Kaṭapayādi, pe tabelul clasic, citit de la stânga la dreapta. Cuvintele sunt inventate, silabă cu silabă,
    și se scriu cu cratimă între silabe. Fiecare răspuns e verificat prin decodare.

    Ușor: ce număr de 3 cifre ascunde un cuvânt de 3 silabe; doar consoane fără semne și fără h
          (k p y r g b l v m c t s j d h n), vocale a, i, u, e, o; prima cifră nu e 0; cifra 9 nu apare
          (în tabel are doar consoane cu h).
    Mediu, pe rând (i % 2): decodare de 4 silabe din tot tabelul (măcar o consoană cu semn sau cu h, vocale și lungi);
          codare: un număr de 4 cifre scris cu silabe (orice răspuns cu silabele potrivite e bun; se dă un exemplu).
    Greu, pe rând (i % 3): decodare de 5 silabe cu una sau două grupuri de consoane lipite, nu în prima silabă (contează ultima);
          două numere de 2 cifre în silabe, adunate sau scăzute (rezultat ≥ 10), rezultatul în cifre și în silabe;
          un număr de 4 cifre scris cu o singură silabă greșită: care e.
    Oral, pe rând (i % 2): ce cifră ascunde o silabă; spune o silabă pentru o cifră.
    """
    if nivel == "usor":
        return _usor(rng)
    if nivel == "oral":
        return _oral(rng, i)
    if nivel == "mediu":
        return _decodare_mediu(rng) if i % 2 == 0 else _codare(rng)
    return (_conjuncte, _aritmetica, _greseala)[i % 3](rng)
