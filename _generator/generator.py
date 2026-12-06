"""Generator de exerciții pentru fișele de concept (matematică vedică pentru copiii avansați).

Fiecare concept are o funcție ``ex_<cod>(nivel, rng)`` înregistrată cu ``@concept("1.04")``.
Funcția întoarce un exercițiu: ``{"enunt": str, "raspuns": str}``.
Nivelurile sunt ``usor``, ``mediu``, ``greu``, ``oral``.
``genereaza(cod, nivel, n, seed)`` dă ``n`` exerciții distincte, mereu aceleași pentru același seed.

Rețeta fiecărui concept e scrisă în cuvinte în secțiunea 12 a fișei lui; codul de aici trebuie să o urmeze.
Nucleul (registrul, `genereaza`, ajutoarele) e în `nucleu.py`; conceptele din loturile 2-5 sunt în `concepte/`.
Fără dependențe externe. Rulare de probă: ``python -X utf8 generator.py 1.04``.
"""
import importlib
import pathlib
import sys

from nucleu import GENERATOARE, NIVELURI, _cheie, _fara_zero_final, _radacina, concept, genereaza  # noqa: F401

# ---------------------------------------------------------------- Treapta 1

@concept("1.04")
def ex_1_04(nivel, rng, i=0):
    """Toate din 9 și ultimul din 10: complementul față de un număr rotund.

    Ușor: 100 − a, a în 11..99 fără 0 final; cam o treime ca rest la o bancnotă de 100 lei.
    Mediu: 1000 − a, a în 101..999 fără 0 final.
    Greu: trei familii, pe rând (i % 3), ca blocul să le aibă pe toate în părți egale:
          10000 − a (a în 1001..9999 fără 0 final);
          1000 − a cu a terminat în 0 (a în 110..990, pas 10);
          m − a cu m în {2000..9000} și a în 1001..m−1 fără 0 final.
    Oral: 100 − a, a în 11..99 fără 0 final.
    ``i`` e poziția exercițiului în bloc (0, 1, 2...); ``genereaza`` o trimite automat.
    """
    if nivel == "oral":
        a = _fara_zero_final(rng, 11, 99)
        return {"enunt": f"100 − {a}", "raspuns": str(100 - a)}
    if nivel == "usor":
        a = _fara_zero_final(rng, 11, 99)
        if rng.random() < 0.33:
            return {"enunt": f"Plătești {a} lei cu o bancnotă de 100 lei. Cât primești înapoi?",
                    "raspuns": f"{100 - a} lei"}
        return {"enunt": f"100 − {a}", "raspuns": str(100 - a)}
    if nivel == "mediu":
        a = _fara_zero_final(rng, 101, 999)
        return {"enunt": f"1000 − {a}", "raspuns": str(1000 - a)}
    familie = ("zece_mii", "zerouri", "rotund")[i % 3]
    if familie == "zece_mii":
        a = _fara_zero_final(rng, 1001, 9999)
        return {"enunt": f"10000 − {a}", "raspuns": str(10000 - a)}
    if familie == "zerouri":
        a = rng.randint(11, 99) * 10
        return {"enunt": f"1000 − {a}", "raspuns": str(1000 - a)}
    m = rng.randint(2, 9) * 1000
    a = _fara_zero_final(rng, 1001, m - 1)
    return {"enunt": f"{m} − {a}", "raspuns": str(m - a)}


@concept("1.01")
def ex_1_01(nivel, rng, i=0):
    """Cercul celor zece puncte: perechile până la 10 și până la zecea următoare.

    Ușor: perechea lui a până la 10 (a în 1..9) sau a lui a0 până la 100, în trei forme de enunț
          (fără forma "? + a = 10", pe care verificatorul fișelor ar citi-o ca egalitate).
    Mediu: a + ? = zecea următoare, a în 11..89 fără 0 final.
    Greu: trei familii, pe rând (i % 3): a + ? = 100 (a în 11..99 fără 0 final);
          a + ? = 10·k, a în 11..69 fără 0 final, 10·k între zecea următoare + 10 și 90;
          patru numere de 2 cifre care formează două perechi de unități cu suma 10, amestecate.
    Oral: perechea lui a până la 10 sau a lui a0 până la 100.
    """
    if nivel in ("usor", "oral"):
        a = rng.randint(1, 9)
        x, tot = (a, 10) if rng.random() < 0.5 else (a * 10, 100)
        forme = ([f"Perechea lui {x} până la {tot}", f"{x} + ? = {tot}", f"Cât îi trebuie lui {x} până la {tot}?"] if nivel == "usor"
                 else [f"Perechea lui {x} până la {tot}", f"{x} și cât fac {tot}?"])
        return {"enunt": rng.choice(forme), "raspuns": str(tot - x)}
    if nivel == "mediu":
        a = _fara_zero_final(rng, 11, 89)
        z = (a // 10 + 1) * 10
        return {"enunt": f"{a} + ? = {z}", "raspuns": str(z - a)}
    familie = ("suta", "zeci", "perechi")[i % 3]
    if familie == "suta":
        a = _fara_zero_final(rng, 11, 99)
        return {"enunt": f"{a} + ? = 100", "raspuns": str(100 - a)}
    if familie == "zeci":
        a = _fara_zero_final(rng, 11, 69)
        t = rng.randint(a // 10 + 2, 9) * 10
        return {"enunt": f"{a} + ? = {t}", "raspuns": str(t - a)}
    u1, u2 = rng.randint(1, 9), rng.randint(1, 9)
    numere = [rng.randint(1, 4) * 10 + u1, rng.randint(1, 4) * 10 + (10 - u1),
              rng.randint(1, 4) * 10 + u2, rng.randint(1, 4) * 10 + (10 - u2)]
    rng.shuffle(numere)
    return {"enunt": " + ".join(map(str, numere)), "raspuns": str(sum(numere))}


@concept("1.03")
def ex_1_03(nivel, rng, i=0):
    """Prin adunare și prin scădere: +7 ca +10 − 3, −8 ca −10 + 2, +28 ca +30 − 2.

    Ușor: a + b, a în 11..89, b în 6..9, cu trecere peste zece (unitățile lui a + b ≥ 10).
    Mediu: a − b, a în 21..99, b în 6..9, cu împrumut (unitățile lui a < b).
    Greu: a + b și a − b pe rând (i % 2), a în 101..999, b cu 1-3 sub o zece (17..19, 27..29, ..., 97..99).
    Oral: a + 9 sau a + 8, cu trecere peste zece, a în 11..89.
    """
    if nivel == "usor":
        while True:
            a, b = rng.randint(11, 89), rng.randint(6, 9)
            if a % 10 + b >= 10:
                return {"enunt": f"{a} + {b}", "raspuns": str(a + b)}
    if nivel == "mediu":
        while True:
            a, b = rng.randint(21, 99), rng.randint(6, 9)
            if a % 10 < b:
                return {"enunt": f"{a} − {b}", "raspuns": str(a - b)}
    if nivel == "greu":
        a = rng.randint(101, 999)
        b = rng.randint(1, 9) * 10 + rng.randint(7, 9)
        if i % 2 == 0:
            return {"enunt": f"{a} + {b}", "raspuns": str(a + b)}
        return {"enunt": f"{a} − {b}", "raspuns": str(a - b)}
    while True:
        a, b = rng.randint(11, 89), rng.choice((8, 9))
        if a % 10 + b >= 10:
            return {"enunt": f"{a} + {b}", "raspuns": str(a + b)}


@concept("1.06")
def ex_1_06(nivel, rng, i=0):
    """Suma cifrelor redusă la o cifră (0 devine 9) și eliminarea lui 9.

    Ușor: a în 100..999.
    Mediu: a de 4-5 cifre care are un 9 sau două cifre cu suma 9 (ca eliminarea să aibă ce elimina).
    Greu: pe rând (i % 2): a de 6-7 cifre; sau un număr de 5-6 cifre cu o cifră lipsă (nu prima),
          „ce cifră pui ca suma cifrelor să dea 9", cu răspuns unic în 1..8.
    Oral: a de 2-3 cifre.
    """
    if nivel != "greu" or i % 2 == 0:
        lo, hi = {"usor": (100, 999), "oral": (10, 999), "mediu": (1000, 99999)}.get(nivel, (100000, 9999999))
        while True:
            a = rng.randint(lo, hi)
            c = [int(x) for x in str(a)]
            perechi = any(c[j] + c[k] == 9 for j in range(len(c)) for k in range(j + 1, len(c)))
            if nivel != "mediu" or 9 in c or perechi:
                return {"enunt": f"Suma cifrelor lui {a}, redusă la o cifră", "raspuns": str(_radacina(a))}
    while True:
        c = [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(rng.randint(4, 5))]
        poz = rng.randint(1, len(c) - 1)
        rest = sum(c) - c[poz]
        if rest % 9 != 0:
            break
    d = 9 - rest % 9
    scris = "".join("_" if j == poz else str(x) for j, x in enumerate(c))
    return {"enunt": f"În {scris} lipsește o cifră. Care, ca suma cifrelor să dea 9?", "raspuns": str(d)}


# ---------------------------------------------------------------- Treapta 2

@concept("2.05")
def ex_2_05(nivel, rng, i=0):
    """Numere apropiate de o bază: (a − deficiența lui b) × baza + produsul deficiențelor.

    Ușor: a, b în 91..99 (produsul deficiențelor sub 100, fără transport).
    Mediu: trei familii, pe rând (i % 3): sub 100 cu transport (84..96, produsul deficiențelor între 100 și 144);
           peste 100 (101..109); baza 10 (5..9). Fără 90 (se face direct).
    Greu: trei familii, pe rând (i % 3): mixt (91..99 cu 101..109); baza 1000 (ambele în 992..999
          sau ambele în 1001..1008); baze proporționale (ambele de aceeași parte, 46..54 pe 50 sau 195..205 pe 200).
    Oral: a, b în 94..99.
    """
    def ex(a, b):
        return {"enunt": f"{a} × {b}", "raspuns": str(a * b)}
    if nivel == "usor":
        return ex(rng.randint(91, 99), rng.randint(91, 99))
    if nivel == "oral":
        return ex(rng.randint(94, 99), rng.randint(94, 99))
    familie = i % 3
    if nivel == "mediu":
        if familie == 0:
            while True:
                a, b = rng.randint(84, 96), rng.randint(84, 96)
                if 100 <= (100 - a) * (100 - b) <= 144 and 90 not in (a, b):
                    return ex(a, b)
        if familie == 1:
            return ex(rng.randint(101, 109), rng.randint(101, 109))
        return ex(rng.randint(5, 9), rng.randint(5, 9))
    if familie == 0:
        a, b = rng.randint(91, 99), rng.randint(101, 109)
        return ex(a, b) if rng.random() < 0.5 else ex(b, a)
    if familie == 1:
        if rng.random() < 0.5:
            return ex(rng.randint(992, 999), rng.randint(992, 999))
        return ex(rng.randint(1001, 1008), rng.randint(1001, 1008))
    baza, d = (50, 4) if rng.random() < 0.5 else (200, 5)
    semn = rng.choice((-1, 1))
    return ex(baza + semn * rng.randint(1, d), baza + semn * rng.randint(1, d))


@concept("2.06")
def ex_2_06(nivel, rng, i=0):
    """Ultimul totalizând zece: a × (a + 1) | b × c, și oglinda (a × c + b | b²).

    Ușor: ab × ac cu b + c = 10, a în 1..9.
    Mediu: pqb × pqc cu b + c = 10 și prefixul pq în 10..20.
    Greu: oglinda ab × cb cu a + c = 10, b în 1..9.
    Oral: ab × ac cu b + c = 10, a în 1..5.
    """
    if nivel == "greu":
        a, b = rng.randint(1, 9), rng.randint(1, 9)
        x, y = 10 * a + b, 10 * (10 - a) + b
        return {"enunt": f"{x} × {y}", "raspuns": str(x * y)}
    p = rng.randint(10, 20) if nivel == "mediu" else rng.randint(1, 5 if nivel == "oral" else 9)
    b = rng.randint(1, 9)
    x, y = 10 * p + b, 10 * p + (10 - b)
    return {"enunt": f"{x} × {y}", "raspuns": str(x * y)}


def _2_06_se_potriveste(x, y):
    """Adevărat dacă x × y (2 cifre fiecare) e un caz pentru 2.06: zeci egale și unități cu suma 10, sau oglinda."""
    a, b, c, d = x // 10, x % 10, y // 10, y % 10
    return (a == c and b + d == 10) or (b == d and a + c == 10)


@concept("2.09")
def ex_2_09(nivel, rng, i=0):
    """Vertical și încrucișat, 2 cifre × 2 cifre, de la stânga la dreapta: a·c | a·d + b·c | b·d.

    Ușor: cifre 1..4, fără niciun transport (a·d + b·c ≤ 9, b·d ≤ 9).
    Mediu: exact un transport: fie din dreapta (b·d ≥ 10, mijlocul rămâne sub 10), fie din mijloc
           (b·d sub 10, a·d + b·c ≥ 10); mijlocul cel mult 12, dreapta cel mult 20.
    Greu: toate cifrele în 4..9; se exclud perechile pentru 2.06 și cele cu ambii factori în 91..99 (2.05).
    Oral: cifre 1..3, fără niciun transport.
    Nicăieri factorul 11 (are fișa lui, 2.02).
    """
    def ex(x, y):
        return {"enunt": f"{x} × {y}", "raspuns": str(x * y)}
    if nivel in ("usor", "oral"):
        hi = 4 if nivel == "usor" else 3
        while True:
            a, b, c, d = (rng.randint(1, hi) for _ in range(4))
            if a * d + b * c <= 9 and b * d <= 9 and 11 not in (10 * a + b, 10 * c + d):
                return ex(10 * a + b, 10 * c + d)
    if nivel == "mediu":
        while True:
            a, b, c, d = (rng.randint(1, 9) for _ in range(4))
            transporturi = (b * d >= 10) + (a * d + b * c + b * d // 10 >= 10)
            if transporturi == 1 and a * d + b * c <= 12 and b * d <= 20 and 11 not in (10 * a + b, 10 * c + d):
                return ex(10 * a + b, 10 * c + d)
    while True:
        x, y = 10 * rng.randint(4, 9) + rng.randint(4, 9), 10 * rng.randint(4, 9) + rng.randint(4, 9)
        if not _2_06_se_potriveste(x, y) and not (x >= 91 and y >= 91):
            return ex(x, y)


def _schimba_o_cifra(rng, n):
    """n cu o cifră schimbată astfel încât suma cifrelor să se schimbe (și fără 0 în față)."""
    s = str(n)
    while True:
        j = rng.randrange(len(s))
        nou = rng.randint(1 if j == 0 else 0, 9)
        if (nou - int(s[j])) % 9 != 0:
            return int(s[:j] + str(nou) + s[j + 1:])


def _inverseaza_doua_cifre(rng, n):
    """n cu două cifre vecine, diferite, inversate (suma cifrelor rămâne aceeași, fără 0 în față); None dacă nu se poate."""
    s = str(n)
    locuri = [j for j in range(len(s) - 1) if s[j] != s[j + 1] and not (j == 0 and s[1] == "0")]
    if not locuri:
        return None
    j = rng.choice(locuri)
    return int(s[:j] + s[j + 1] + s[j] + s[j + 2:])


# Ordinea corect/greșit într-un bloc de 10: 5 și 5, amestecate, ca răspunsul să nu se ghicească după tipar.
_CORECT_2_12 = (True, False, False, True, False, True, True, False, True, False)


@concept("2.12")
def ex_2_12(nivel, rng, i=0):
    """Verificarea înmulțirii prin suma cifrelor.

    Ușor: ab × cd (11..99) cu un rezultat propus; corect sau cu o cifră greșită, după _CORECT_2_12 (5 din 10, amestecat)
          care schimbă suma cifrelor.
    Mediu: la fel, cu abc × d sau abc × de (abc în 101..999, al doilea factor în 2..99).
    Greu: ab × cd; corect sau cu două cifre vecine inversate (aceeași ordine amestecată), pe care verificarea NU le prinde.
    Oral: ce cifră trebuie să dea verificarea pentru ab × cd (suma cifrelor produsului, redusă).
    """
    if nivel == "oral":
        a, b = rng.randint(11, 99), rng.randint(11, 99)
        return {"enunt": f"Verificarea pentru {a} × {b}: ce cifră trebuie să dea produsul?",
                "raspuns": str(_radacina(_radacina(a) * _radacina(b)))}
    if nivel == "mediu":
        a, b = rng.randint(101, 999), rng.randint(2, 99)
    else:
        a, b = rng.randint(11, 99), rng.randint(11, 99)
    p = a * b
    if nivel == "greu":
        if _CORECT_2_12[i % 10]:
            return {"enunt": f"{a} × {b} face {p}. Verificarea prin suma cifrelor iese. E corect?", "raspuns": "da"}
        while _inverseaza_doua_cifre(rng, p) is None:
            a, b = rng.randint(11, 99), rng.randint(11, 99)
            p = a * b
        c = _inverseaza_doua_cifre(rng, p)
        return {"enunt": f"{a} × {b} face {c}. Verificarea prin suma cifrelor iese. E corect?",
                "raspuns": f"nu, corect e {p}"}
    c = p if _CORECT_2_12[i % 10] else _schimba_o_cifra(rng, p)
    v = _radacina(_radacina(a) * _radacina(b))
    raspuns = f"da (verificare: {v} și {v})" if c == p else f"nu (verificare: {v} și {_radacina(c)})"
    return {"enunt": f"{a} × {b} face {c}. E corect?", "raspuns": raspuns}


# ---------------------------------------------------------------- Restul conceptelor
# Fiecare concept din loturile 2-5 stă în propriul modul, `concepte/c_x_xx.py`, și se înregistrează la import.

for _f in sorted((pathlib.Path(__file__).resolve().parent / "concepte").glob("c_*.py")):
    importlib.import_module(f"concepte.{_f.stem}")


if __name__ == "__main__":
    cod = sys.argv[1] if len(sys.argv) > 1 else "1.04"
    for nivel in NIVELURI:
        print(f"--- {cod} / {nivel}")
        for e in genereaza(cod, nivel, 5 if nivel == "oral" else 10, seed=1):
            print(f"  {e['enunt']}  ->  {e['raspuns']}")
