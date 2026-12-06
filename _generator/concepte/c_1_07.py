"""1.07 - Calculul de la stânga la dreapta: aduni și scazi începând cu cifra cea mai mare, cu o privire la coloana următoare."""
from nucleu import concept


def _cifre(n, k):
    """Cifrele lui n pe k poziții, de la stânga."""
    return [int(c) for c in str(n).zfill(k)]


def _transporturi(a, b, k):
    """Câte coloane (din k) dau transport la adunarea a + b."""
    x, y, t, n = _cifre(a, k)[::-1], _cifre(b, k)[::-1], 0, 0
    for p, q in zip(x, y):
        t = 1 if p + q + t >= 10 else 0
        n += t
    return n


def _imprumuturi(a, b, k):
    """Câte coloane (din k) cer împrumut la scăderea a − b (a > b)."""
    x, y, t, n = _cifre(a, k)[::-1], _cifre(b, k)[::-1], 0, 0
    for p, q in zip(x, y):
        t = 1 if p - q - t < 0 else 0
        n += t
    return n


@concept("1.07")
def ex_1_07(nivel, rng, i=0):
    """De la stânga la dreapta: întâi coloana din stânga, cu o privire la coloana următoare.

    Ușor: ab + cd, ambele în 11..89 fără 0 final, suma sub 100; pe rând (i % 2): fără transport;
          cu transport de la unități.
    Mediu: abc + def, ambele în 101..899 fără 0 final, cu cel puțin un transport.
    Greu: abc − def, a în 201..999 și b în 101..899, fără 0 final, cu cel puțin un împrumut,
          diferența cel puțin 100 și cifrele zecilor diferite (când sunt egale, privirea trebuie dusă
          două coloane mai departe; cazul rămâne în exemplele lucrate).
    Oral: ab + cd, ambele în 11..89 fără 0 final, cu transport de la unități (suma poate trece de 100).
    """
    if nivel in ("usor", "oral"):
        while True:
            a, b = rng.randint(11, 89), rng.randint(11, 89)
            if a % 10 == 0 or b % 10 == 0:
                continue
            cu_transport = a % 10 + b % 10 >= 10
            if nivel == "oral":
                if cu_transport:
                    break
                continue
            if a + b < 100 and cu_transport == (i % 2 == 1):
                break
        return {"enunt": f"{a} + {b}", "raspuns": str(a + b)}
    if nivel == "mediu":
        while True:
            a, b = rng.randint(101, 899), rng.randint(101, 899)
            if a % 10 and b % 10 and _transporturi(a, b, 3) >= 1:
                return {"enunt": f"{a} + {b}", "raspuns": str(a + b)}
    while True:
        a, b = rng.randint(201, 999), rng.randint(101, 899)
        if (a % 10 and b % 10 and a - b >= 100 and _imprumuturi(a, b, 3) >= 1
                and _cifre(a, 3)[1] != _cifre(b, 3)[1]):
            return {"enunt": f"{a} − {b}", "raspuns": str(a - b)}
