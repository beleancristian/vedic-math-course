"""3.11 - Primul cu primul și ultimul cu ultimul: câtul unei împărțiri exacte din prima și din ultima cifră."""
from nucleu import concept


def prima_cifra(D, d):
    """Prima cifră a câtului D ÷ d și câte cifre are câtul."""
    q = D // d
    return int(str(q)[0]), len(str(q))


def candidati(D, d):
    """Cifrele u cu (ultima cifră a lui d) × u terminat în ultima cifră a lui D."""
    return [u for u in range(10) if (d % 10) * u % 10 == D % 10]


def _exacta(rng, d, qlo, qhi, Dlo, Dhi):
    """D = d × q exact, q de două cifre în [qlo, qhi], D în [Dlo, Dhi] și fără 0 final."""
    while True:
        q = rng.randint(qlo, qhi)
        D = d * q
        if Dlo <= D <= Dhi and D % 10:
            return D, q


@concept("3.11")
def ex_3_11(nivel, rng, i=0):
    """Rețeta (identică cu secțiunea 12 a fișei):

    Ușor: „D ÷ d: cu ce cifră începe câtul și câte cifre are?", d în 2..9; pe rând (i % 3) trei familii:
          D în 100..999 cu prima cifră mai mică decât d (câtul are 2 cifre);
          D în 1000..9999 cu prima cifră mai mică decât d (câtul are 3 cifre);
          D în 100..9999 cu prima cifră cel puțin d, d în 2..4 (câtul are tot atâtea cifre cât D; cu d mic,
          prima cifră a câtului nu iese mereu 1).
    Mediu: „D ÷ d se împarte exact. Cu ce cifră se termină câtul?", d în 13..99 terminat în 3, 7 sau 9
           (la 1 ultima cifră se vede direct), câtul de două cifre, D de patru cifre, fără 0 final
           (un singur răspuns posibil).
    Greu: „Câtul exact: D ÷ d", câtul de două cifre, D fără 0 final; pe rând (i % 3) două familii cu d în 21..99
          terminat în 1, 3, 7, 9 și una cu d terminat în 2, 4, 6, 8 (două cifre posibile la final; alegi cu
          d × (zeci și 5)).
    Oral: „Ce cifră, înmulțită cu m, dă un număr terminat în t?", m în 3, 7, 9, t în 1..9.
    """
    if nivel == "oral":
        m, t = rng.choice((3, 7, 9)), rng.randint(1, 9)
        u = candidati(t, m)[0]
        return {"enunt": f"Ce cifră, înmulțită cu {m}, dă un număr terminat în {t}?",
                "raspuns": f"{u} ({m} × {u} face {m * u})"}
    if nivel == "usor":
        familie = i % 3
        if familie == 2:
            d = rng.randint(2, 4)
            cifre = rng.choice((3, 4))
            D = rng.randint(d * 10 ** (cifre - 1), 10 ** cifre - 1)
        else:
            d = rng.randint(2, 9)
            cifre = 3 if familie == 0 else 4
            D = rng.randint(10 ** (cifre - 1), d * 10 ** (cifre - 1) - 1)
        c, n = prima_cifra(D, d)
        q, r = divmod(D, d)
        rest = f"{q} rest {r}" if r else f"{q}, fără rest"
        return {"enunt": f"{D} ÷ {d}: cu ce cifră începe câtul și câte cifre are?",
                "raspuns": f"{c}, iar câtul are {n} cifre ({rest})"}
    if nivel == "mediu":
        while True:
            d = rng.randint(11, 99)
            if d % 10 in (3, 7, 9) and d * 99 >= 1000:
                break
        D, q = _exacta(rng, d, 11, 99, 1000, 9999)
        u = q % 10
        return {"enunt": f"{D} ÷ {d} se împarte exact. Cu ce cifră se termină câtul?",
                "raspuns": f"{u} ({d % 10} × {u} face {d % 10 * u}; câtul e {q})"}
    par = i % 3 == 2
    while True:
        d = rng.randint(21, 99)
        if (d % 10 in (2, 4, 6, 8)) if par else (d % 10 in (1, 3, 7, 9)):
            break
    D, q = _exacta(rng, d, 11, 99, 100, 9999)
    return {"enunt": f"Câtul exact: {D} ÷ {d}", "raspuns": str(q)}
