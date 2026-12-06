"""2.14 - Înmulțirea țărănească rusească: înjumătățești în stânga, dublezi în dreapta, aduni rândurile cu stânga impară."""
from nucleu import concept

PUTERI_ALE_LUI_2 = {1, 2, 4, 8, 16, 32, 64}


def randuri_pastrate(a, b):
    """Numerele din dreapta care rămân (rândurile unde numărul din stânga e impar), de sus în jos."""
    pastrate = []
    while a >= 1:
        if a % 2:
            pastrate.append(b)
        a, b = a // 2, b * 2
    return pastrate


@concept("2.14")
def ex_2_14(nivel, rng, i=0):
    """Tabelul cu două coloane: stânga se înjumătățește (fără rest), dreapta se dublează.

    Numărul mai mic stă în stânga (se înjumătățește); în stânga nu apare o putere a lui 2
    (ar rămâne un singur rând, adică doar dublare, 1.05); niciun factor nu se termină în 0.
    Ușor: a × b, a în {3, 5, 6, 7}, b în 11..30.
    Mediu: a în 11..25, b în 11..40 (numărul mai mic trece în stânga, deci stânga e cel mult 25).
    Greu: a în 26..60, b în 20..99 (numărul mai mic trece în stânga, deci stânga poate fi și 21..25).
    Oral: pe rând (i % 2): dublul lui a (13..99); jumătatea lui a par (22..198); fără 0 final.
    Răspunsul: produsul, cu rândurile păstrate în paranteză.
    """
    if nivel == "oral":
        while True:
            a = rng.randint(13, 99) if i % 2 == 0 else 2 * rng.randint(11, 99)
            if a % 10:
                break
        if i % 2 == 0:
            return {"enunt": f"Dublul lui {a}", "raspuns": str(2 * a)}
        return {"enunt": f"Jumătatea lui {a}", "raspuns": str(a // 2)}
    while True:
        if nivel == "usor":
            a, b = rng.choice((3, 5, 6, 7)), rng.randint(11, 30)
        elif nivel == "mediu":
            a, b = rng.randint(11, 25), rng.randint(11, 40)
        else:
            a, b = rng.randint(26, 60), rng.randint(20, 99)
        a, b = min(a, b), max(a, b)
        if a not in PUTERI_ALE_LUI_2 and a % 10 and b % 10:
            break
    randuri = randuri_pastrate(a, b)
    return {"enunt": f"{a} × {b}", "raspuns": f"{a * b} ({' + '.join(map(str, randuri))})"}
