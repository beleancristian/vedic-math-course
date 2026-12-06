"""3.10 - Verificarea împărțirii prin suma cifrelor: câtul ori împărțitorul plus restul, pe sume de cifre, trebuie să dea deîmpărțitul."""
from nucleu import concept, _radacina

# Ce exerciții sunt corecte în fiecare bloc de 10, după poziție: jumătate, dar fără alternanța corect-greșit-corect.
TIPAR = (1, 0, 0, 1, 0, 1, 1, 0, 1, 0)


def control(q, d, r):
    """Cifra de control pentru cât × împărțitor + rest, calculată pe sume de cifre, cum o face copilul."""
    return _radacina(_radacina(q) * _radacina(d) + _radacina(r))


def scrie(q, r):
    """Cum apare rezultatul propus în enunț: „59 rest 14" sau „45 fără rest"."""
    return f"{q} rest {r}" if r else f"{q} fără rest"


def _schimba_o_cifra(rng, q, r, d, D):
    """O singură greșeală pe care verificarea O PRINDE: o cifră a câtului (de două ori din trei) sau restul schimbat.

    Câtul păstrează numărul de cifre (fără 0 în față); restul rămâne mai mic decât împărțitorul.
    """
    while True:
        q2, r2 = q, r
        if rng.random() < 0.67:
            s = str(q)
            j = rng.randrange(len(s))
            q2 = int(s[:j] + str(rng.randint(1 if j == 0 else 0, 9)) + s[j + 1:])
        else:
            r2 = rng.randint(0, d - 1)
        if (q2, r2) != (q, r) and control(q2, d, r2) != _radacina(D):
            return q2, r2


def _inverseaza_in_cat(rng, q):
    """Câtul cu două cifre vecine, diferite, inversate (fără 0 în față); None dacă nu se poate."""
    s = str(q)
    locuri = [j for j in range(len(s) - 1) if s[j] != s[j + 1] and not (j == 0 and s[1] == "0")]
    if not locuri:
        return None
    j = rng.choice(locuri)
    return int(s[:j] + s[j + 1] + s[j] + s[j + 2:])


def _impartitor(rng, lo, hi, multiplu_de_9=False):
    """Un împărțitor în [lo, hi], fără multiplii lui 10; multiplu de 9 doar dacă se cere."""
    while True:
        d = rng.randint(lo, hi)
        if d % 10 and (d % 9 == 0) == multiplu_de_9:
            return d


def _impartire(rng, lo, hi, d):
    """Un deîmpărțit D în [lo, hi] și câtul și restul lui la d."""
    D = rng.randint(lo, hi)
    return D, D // d, D % d


@concept("3.10")
def ex_3_10(nivel, rng, i=0):
    """Rețeta (identică cu secțiunea 12 a fișei):

    Ușor: „D ÷ d face q rest r. E corect?", D în 100..999, d în 2..8; în fiecare bloc de 10, jumătate corecte,
          jumătate cu o singură greșeală pe care verificarea o prinde (o cifră a câtului sau restul).
    Mediu: la fel, cu D în 1000..9999 și d în 11..99 (fără multiplii lui 9 și ai lui 10).
    Greu: „D ÷ d face q rest r. Verificarea prin suma cifrelor iese. E corect?", D în 10000..99999;
          pe rând trei familii (i % 3): două cifre vecine inversate în cât; rest prea mare (câtul cu 1 mai mic,
          restul cu d mai mare); împărțitor multiplu de 9 (18..81) cu o cifră a câtului schimbată.
          Jumătate corecte. Toate trec verificarea.
    Oral: „Câtul q, împărțitorul d, restul r: ce sumă a cifrelor trebuie să aibă deîmpărțitul?", q în 11..99,
          d în 2..9, r în 1..d − 1.
    """
    if nivel == "oral":
        q, d = rng.randint(11, 99), rng.randint(2, 9)
        r = rng.randint(1, d - 1)
        v = _radacina(q * d + r)
        sq, sd, sr = _radacina(q), _radacina(d), _radacina(r)
        t = sq * sd + sr
        drum = f"{sq} × {sd} + {sr} face {t}" + (f", adică {v}" if t != v else "")
        return {"enunt": f"Câtul {q}, împărțitorul {d}, restul {r}: ce sumă a cifrelor trebuie să aibă deîmpărțitul?",
                "raspuns": f"{v} ({drum})"}
    corect = bool(TIPAR[i % 10])
    if nivel in ("usor", "mediu"):
        if nivel == "usor":
            d = _impartitor(rng, 2, 8)
            D, q, r = _impartire(rng, 100, 999, d)
        else:
            d = _impartitor(rng, 11, 99)
            D, q, r = _impartire(rng, 1000, 9999, d)
        q2, r2 = (q, r) if corect else _schimba_o_cifra(rng, q, r, d, D)
        a, b = control(q2, d, r2), _radacina(D)
        raspuns = f"da (verificare: {a} și {b})" if corect else f"nu (verificare: {a} și {b})"
        return {"enunt": f"{D} ÷ {d} face {scrie(q2, r2)}. E corect?", "raspuns": raspuns}
    familie = ("inversate", "rest_mare", "multiplu_9")[i % 3]
    while True:
        d = _impartitor(rng, 18, 81, multiplu_de_9=True) if familie == "multiplu_9" else _impartitor(rng, 11, 99)
        D, q, r = _impartire(rng, 10000, 99999, d)
        if corect:
            q2, r2 = q, r
            break
        if familie == "inversate":
            q2, r2 = _inverseaza_in_cat(rng, q), r
            if q2 is not None:
                break
        elif familie == "rest_mare":
            q2, r2 = q - 1, r + d
            break
        else:
            s = str(q)
            j = rng.randrange(len(s))
            q2, r2 = int(s[:j] + str(rng.randint(1 if j == 0 else 0, 9)) + s[j + 1:]), r
            if q2 != q:
                break
    enunt = f"{D} ÷ {d} face {scrie(q2, r2)}. Verificarea prin suma cifrelor iese. E corect?"
    if corect:
        return {"enunt": enunt, "raspuns": "da"}
    motiv = {"inversate": "două cifre ale câtului sunt inversate",
             "rest_mare": f"restul trebuie să fie mai mic decât {d}",
             "multiplu_9": f"{d} e multiplu de 9, iar verificarea nu vede câtul"}[familie]
    return {"enunt": enunt, "raspuns": f"nu, corect e {scrie(q, r)} ({motiv})"}
