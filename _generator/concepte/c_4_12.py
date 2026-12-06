"""4.12 - Restul zecimal în împărțirea directă: împărțirea directă (3.07) continuată după virgulă, cu rotunjire la greu."""
from fractions import Fraction
from math import gcd

from nucleu import concept


def pasii_impartirii_directe(N, d, k):
    """Împărțirea directă a lui N la d (d de două cifre: prima cifră a, indicatorul b), cu k zecimale.

    Întoarce (cifrele câtului, câte dintre ele sunt întregi, pașii). Un pas e un dicționar cu:
    G (deîmpărțitul brut al coloanei), q0 (prima încercare, G // a, cel mult 9), q (cifra rămasă după micșorări),
    micsorari (de câte ori s-a micșorat), urm (deîmpărțitul brut al coloanei următoare, rest × 10 + cifra − q × b).
    Cifra câtului se micșorează cât timp deîmpărțitul brut următor ar ieși negativ (regula din 3.07).
    După ultima cifră a lui N se continuă cu zerouri; ultimul `urm` e restul final.
    """
    a, b = divmod(d, 10)
    D = [int(c) for c in str(N)] + [0] * k
    if D[0] >= a:
        G, col = D[0], 0
    else:
        G, col = 10 * D[0] + D[1], 1
    intregi = len(str(N)) - 1 - col
    cifre, pasi = [], []
    while col < len(D) - 1:
        urm_cifra = D[col + 1]
        q0 = min(9, G // a)
        q = q0
        while 10 * (G - q * a) + urm_cifra - q * b < 0:
            q -= 1
        urm = 10 * (G - q * a) + urm_cifra - q * b
        pasi.append({"G": G, "q0": q0, "q": q, "micsorari": q0 - q, "urm": urm, "cap": G // a > 9})
        cifre.append(q)
        G = urm
        col += 1
    return cifre, intregi, pasi


def trunchiat(N, d, k):
    """N/d cu primele k zecimale, fără rotunjire: 4321, 73, 2 -> "59,19"."""
    s = str(N * 10 ** k // d).rjust(k + 1, "0")
    return f"{s[:-k]},{s[-k:]}"


def rotunjit(N, d, k):
    """N/d rotunjit la k zecimale: se calculează încă o zecimală; 5-9 urcă ultima cifră, 0-4 o lasă."""
    s = str(int(Fraction(N, d) * 10 ** k + Fraction(1, 2))).rjust(k + 1, "0")
    return f"{s[:-k]},{s[-k:]}"


def se_termina_devreme(N, d, k):
    """Adevărat dacă împărțirea se termină (rest 0) după cel mult k zecimale."""
    return (N * 10 ** k) % d == 0


@concept("4.12")
def ex_4_12(nivel, rng, i=0):
    """Restul zecimal în împărțirea directă.

    Ușor: abc ÷ de, prima cifră d în 2..9, indicatorul e în 1..3, abc ≥ de; până la prima zecimală (fără rotunjire).
          Doar exerciții fără nicio micșorare a cifrei câtului, cu rest diferit de 0 la bară și prima zecimală diferită de 0.
    Mediu: abcd ÷ de, d în 3..9, e în 1..9; până la a doua zecimală (fără rotunjire). Fără cazul „împărțirea dă 10",
           fără împărțiri care se termină înainte de a doua zecimală.
    Greu: rotunjit la trei zecimale (se calculează a patra: 5-9 urcă a treia cifră, 0-4 o lasă), pe rând (i % 2):
          abcd ÷ de cu de în 21..98 (fără 0 la sfârșit); ab ÷ cd cu ab < cd (câtul începe cu 0,).
          Fără împărțiri care se termină în cel mult trei zecimale.
    Oral: fracții care se termină, spuse ca zecimale: k/d cu d în {2, 4, 5, 8, 20, 25}, k < d, k prim cu d.
    Răspunsul: câtul zecimal, cu exact numărul de zecimale cerut.
    """
    if nivel == "oral":
        d = rng.choice((2, 4, 5, 8, 8, 20, 25))
        k = rng.randint(1, d - 1)
        while gcd(k, d) != 1:
            k = rng.randint(1, d - 1)
        z = str(Fraction(k, d).numerator * 10 ** 4 // Fraction(k, d).denominator).rjust(4, "0").rstrip("0")
        return {"enunt": f"Spune ca număr zecimal: {k}/{d}", "raspuns": f"0,{z}"}
    while True:
        if nivel == "usor":
            d = 10 * rng.randint(2, 9) + rng.randint(1, 3)
            N = rng.randint(max(100, d), 999)
            cifre, intregi, pasi = pasii_impartirii_directe(N, d, 1)
            if (all(p["micsorari"] == 0 and not p["cap"] for p in pasi) and N % d != 0
                    and (10 * N // d) % 10 != 0):
                return {"enunt": f"Până la prima zecimală: {N} ÷ {d}", "raspuns": trunchiat(N, d, 1)}
        elif nivel == "mediu":
            d = 10 * rng.randint(3, 9) + rng.randint(1, 9)
            N = rng.randint(1000, 9999)
            cifre, intregi, pasi = pasii_impartirii_directe(N, d, 2)
            if not any(p["cap"] for p in pasi) and not se_termina_devreme(N, d, 1):
                return {"enunt": f"Până la a doua zecimală: {N} ÷ {d}", "raspuns": trunchiat(N, d, 2)}
        else:
            d = rng.randint(21, 98)
            if d % 10 == 0:
                continue
            N = rng.randint(1000, 9999) if i % 2 == 0 else rng.randint(10, d - 1)
            if not se_termina_devreme(N, d, 3):
                return {"enunt": f"Rotunjit la trei zecimale: {N} ÷ {d}", "raspuns": rotunjit(N, d, 3)}
