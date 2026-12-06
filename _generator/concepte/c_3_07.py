"""3.07 - Împărțirea directă („giuvaierul coroanei"): orice divizor, pe un singur rând, cu indicatorul."""
from nucleu import concept


def imparte_direct(n, d):
    """Împărțirea directă a lui ``n`` la ``d`` (2 sau 3 cifre), cu indicator pozitiv.

    Divizorul se scrie ca „cifra de împărțire" ``d // 10`` și indicatorul ``d % 10``.
    La fiecare pas: brut = rest × 10 + cifra următoare − indicator × ultima cifră a câtului;
    cifra câtului = brut împărțit la cifra de împărțire, micșorată cât trebuie ca pasul următor
    să nu iasă negativ (fiecare micșorare, și orice cifră tăiată la 9, e o „corecție").
    Întoarce (cât, rest, corecții, pași), cu pașii ca (brut, cifra câtului, rest mic).
    """
    principal, ind = divmod(d, 10)
    cifre = [int(c) for c in str(n)]
    stanga, ultima = cifre[:-1], cifre[-1]
    cat, pasi, rest, corectii = [], [], 0, 0
    for idx, cifra in enumerate(stanga):
        brut = rest * 10 + cifra - ind * (cat[-1] if cat else 0)
        q = brut // principal
        if q > 9:
            q, corectii = 9, corectii + 1
        urm = stanga[idx + 1] if idx + 1 < len(stanga) else ultima
        while (brut - q * principal) * 10 + urm - ind * q < 0:
            q, corectii = q - 1, corectii + 1
        rest = brut - q * principal
        cat.append(q)
        pasi.append((brut, q, rest))
    r = rest * 10 + ultima - ind * cat[-1]
    return int("".join(map(str, cat))), r, corectii, pasi


def imparte_negativ(n, d):
    """Împărțirea directă cu indicator negativ: 79 se scrie 8 1̄ (cifra de împărțire 8, indicatorul −1).

    La fiecare pas indicatorul „negativ" se adună: brut = rest × 10 + cifra + (10 − u) × ultima cifră a câtului.
    Întoarce (cât, rest, pași) dacă drumul merge curat (fiecare cifră a câtului sub 10 și restul final
    mai mic decât divizorul), altfel ``None``.
    """
    principal, plus = d // 10 + 1, 10 - d % 10
    cifre = [int(c) for c in str(n)]
    stanga, ultima = cifre[:-1], cifre[-1]
    cat, pasi, rest = [], [], 0
    for cifra in stanga:
        brut = rest * 10 + cifra + plus * (cat[-1] if cat else 0)
        q = brut // principal
        if q > 9:
            return None
        rest = brut - q * principal
        cat.append(q)
        pasi.append((brut, q, rest))
    r = rest * 10 + ultima + plus * cat[-1]
    if not 0 <= r < d:
        return None
    return int("".join(map(str, cat))), r, pasi


def _ex(n, d, text="Câtul și restul"):
    q, r = divmod(n, d)
    return {"enunt": f"{text}: {n} ÷ {d}", "raspuns": f"{q} rest {r}"}


def _divizor(rng, lo, hi, unitati):
    while True:
        d = rng.randint(lo, hi)
        if d % 10 in unitati:
            return d


def _cauta(rng, alege_d, lo, hi, bun, text=lambda d: "Câtul și restul"):
    """Alege întâi divizorul (uniform), apoi caută un deîmpărțit potrivit; dacă nu găsește, alt divizor."""
    while True:
        d = alege_d()
        for _ in range(200):
            n = rng.randint(lo, hi)
            if bun(n, d):
                return _ex(n, d, text(d))


@concept("3.07")
def ex_3_07(nivel, rng, i=0):
    """Împărțirea directă; răspunsul e „cât rest r".

    Ușor: abc ÷ d, d în 11..15 sau 21..25 (indicator 1..5), fără nicio corecție, câtul cel puțin 11.
    Mediu: abcd ÷ d, d în 31..79 cu unitățile 1..6 (indicator mic), câtul de cel puțin două cifre;
           pe rând (i % 2): fără corecție / cu exact o corecție.
    Greu: trei familii, pe rând (i % 3):
          abcde ÷ d, d în 21..69 cu unitățile 1..6, cel mult două corecții;
          indicator negativ: 4-5 cifre ÷ d, d în 27..89 cu unitățile 7, 8, 9 (79 scris 8 1̄),
          drum curat (fiecare cifră a câtului sub 10, restul sub divizor);
          divizor de 3 cifre, 101..129 fără 110 și 120 (cifra de împărțire 10, 11 sau 12, indicatorul
          ultima cifră), deîmpărțit de 4-5 cifre, cel mult o corecție.
    Oral: 2-3 cifre ÷ d, d în 11..15, fără corecție, câtul cel puțin 2 și diferit de 10.
    """
    if nivel in ("usor", "oral"):
        lo, hi, dlo, dhi, qmin = (100, 999, 11, 25, 11) if nivel == "usor" else (20, 999, 11, 15, 2)
        return _cauta(rng, lambda: _divizor(rng, dlo, dhi, range(1, 6)), lo, hi,
                      lambda n, d: imparte_direct(n, d)[2] == 0 and n // d >= qmin and n // d != 10)
    if nivel == "mediu":
        vrea = i % 2
        return _cauta(rng, lambda: _divizor(rng, 31, 79, range(1, 7)), 1000, 9999,
                      lambda n, d: imparte_direct(n, d)[2] == vrea and n // d >= 10)
    familie = ("cinci_cifre", "negativ", "trei_cifre")[i % 3]
    if familie == "cinci_cifre":
        return _cauta(rng, lambda: _divizor(rng, 21, 69, range(1, 7)), 10000, 99999,
                      lambda n, d: imparte_direct(n, d)[2] <= 2)
    if familie == "negativ":
        return _cauta(rng, lambda: _divizor(rng, 27, 89, (7, 8, 9)), 1000, 99999,
                      lambda n, d: imparte_negativ(n, d) is not None and n // d >= 10,
                      lambda d: f"Câtul și restul, cu {d} scris {d // 10 + 1} {10 - d % 10}\u0304")
    return _cauta(rng, lambda: _divizor(rng, 101, 129, range(1, 10)), 1000, 99999,
                  lambda n, d: imparte_direct(n, d)[2] <= 1)
