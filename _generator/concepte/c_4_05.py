"""4.05 - Pătratul numerelor apropiate de o bază: (numărul ± cât îi lipsește) ori baza, plus pătratul a cât îi lipsește."""
from nucleu import concept


def _patrat(n):
    return {"enunt": f"{n}²", "raspuns": str(n * n)}


def _langa(rng, baza, dmin, dmax):
    """Un număr baza ± d, cu d în dmin..dmax, de oricare parte a bazei, care nu se termină în 0."""
    while True:
        n = baza + rng.choice((-1, 1)) * rng.randint(dmin, dmax)
        if n % 10:
            return n


@concept("4.05")
def ex_4_05(nivel, rng, i=0):
    """Pătratul unui număr apropiat de o bază.

    Ușor: două familii, pe rând (i % 2): baza 100 cu deficiența 1..9 (91..99, 101..109);
          baza 1000 cu deficiența 1..9 (991..999, 1001..1009; partea dreaptă se scrie cu trei cifre).
    Mediu: trei familii, în ordinea transport, mie, zece, mie (i % 4): baza 100 cu transport
           (deficiența 11..15: 85..89, 111..115); baza 1000 cu deficiența 11..19 (981..989, 1011..1019);
           baza 10 (11..19; pătratele 1-10 copilul le știe pe de rost).
    Greu: trei familii, pe rând (i % 3): baza 50 (44..56, fără 50); baza 200 sau 300 (deficiența 1..9);
          departe de bază, jumătate-jumătate: baza 100 cu deficiența 16..19 (81..84, 116..119)
          sau baza 10000 cu deficiența 1..19 (9981..9999, 10001..10019).
    Oral: baza 100 cu deficiența 1..9 (91..99, 101..109).
    Se exclude: baza însăși și orice număr terminat în 0.
    Răspunsul: pătratul.
    """
    if nivel == "oral":
        return _patrat(_langa(rng, 100, 1, 9))
    if nivel == "usor":
        return _patrat(_langa(rng, (100, 1000)[i % 2], 1, 9))
    if nivel == "mediu":
        familie = ("transport", "mie", "zece", "mie")[i % 4]
        if familie == "transport":
            return _patrat(_langa(rng, 100, 11, 15))
        if familie == "zece":
            return _patrat(rng.randint(11, 19))
        return _patrat(_langa(rng, 1000, 11, 19))
    familie = i % 3
    if familie == 0:
        return _patrat(_langa(rng, 50, 1, 6))
    if familie == 1:
        return _patrat(_langa(rng, rng.choice((200, 300)), 1, 9))
    if rng.random() < 0.5:
        return _patrat(_langa(rng, 100, 16, 19))
    return _patrat(_langa(rng, 10000, 1, 19))
