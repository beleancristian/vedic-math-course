"""Materialele de printat pentru ghidul 3.02 - Împărțirea la 4 și 8 prin înjumătățire.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_02.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.02 - Impartirea la 4 si 8 prin injumatatire/Materiale/`.
"""
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   cartonase, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.02 - Impartirea la 4 si 8 prin injumatatire" / "Materiale")


def sageata_vert(d, x, y1, y2, col, grosime=14, cap=40):
    """Săgeată verticală de la y1 la y2 (în jos dacă y2 > y1, în sus altfel)."""
    semn = 1 if y2 > y1 else -1
    linie(d, (x, y1), (x, y2 - semn * cap), col, grosime)
    d.polygon([((x - cap) * S, (y2 - semn * cap * 1.6) * S), ((x + cap) * S, (y2 - semn * cap * 1.6) * S), (x * S, y2 * S)], fill=col)


def sageata(d, a, b, col, grosime=12, cap=36):
    """Săgeată dreaptă de la a la b, în orice direcție."""
    import math
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    baza = (b[0] - ux * cap * 1.6, b[1] - uy * cap * 1.6)
    linie(d, a, baza, col, grosime)
    px, py = -uy * cap, ux * cap
    d.polygon([((baza[0] + px) * S, (baza[1] + py) * S), ((baza[0] - px) * S, (baza[1] - py) * S), (b[0] * S, b[1] * S)], fill=col)


def cutie(d, c, t, lat=380, inalt=200, col=MOV, px=110, umplere=ALB):
    x, y = c
    dreptunghi(d, (x - lat / 2, y - inalt / 2), (x + lat / 2, y + inalt / 2), col, umplere, 8, 40)
    text(d, (x, y), t, px, col, bold=True)


def doua_culori(d, c, prima, rest, px, col1, col2):
    """Un număr scris din două bucăți colorate diferit, centrat în c (de exemplu „1” roz + „7” mov)."""
    f = font(px, True)
    l1, l2 = f.getlength(prima) / S, f.getlength(rest) / S
    x0 = c[0] - (l1 + l2) / 2
    text(d, (x0, c[1]), prima, px, col1, bold=True, ancora="lm")
    text(d, (x0 + l1, c[1]), rest, px, col2, bold=True, ancora="lm")


def jumatatea_de_la_stanga():
    """372 înjumătățit cifră cu cifră, de la stânga; ce rămâne trece la dreapta ca 10."""
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Jumătatea lui 372, de la stânga", 120, MOV, bold=True)
    text(d, (1754, 285), "Ce rămâne dintr-o cifră impară trece la cifra din dreapta", 60, GRI)
    xs = (1150, 1950, 2750)
    y_nr, y_inj, y_jum = 560, 1010, 1460
    x_et = 560
    text(d, (x_et, y_nr), "numărul", 64, GRI, ancora="rm")
    text(d, (x_et, y_inj), "înjumătățesc", 64, GRI, ancora="rm")
    text(d, (x_et, y_jum), "jumătatea", 64, TURCOAZ, ancora="rm")
    for x, cifra in zip(xs, "372"):
        cutie(d, (x, y_nr), cifra, 240, 220, MOV, 130)
    # ce înjumătățesc: 3, apoi 1 + 7 = 17, apoi 1 + 2 = 12
    cutie(d, (xs[0], y_inj), "3", 300, 220, MOV, 130)
    for x, cifra in zip(xs[1:], "72"):
        dreptunghi(d, (x - 150, y_inj - 110), (x + 150, y_inj + 110), MOV, ALB, 8, 40)
        doua_culori(d, (x, y_inj), "1", cifra, 130, ROZ, MOV)
    for x in xs:
        sageata_vert(d, x, y_nr + 125, y_inj - 125, GRI, 8, 26)
        sageata_vert(d, x, y_inj + 125, y_jum - 125, TURCOAZ, 12, 32)
    for x, j in zip(xs, "186"):
        cutie(d, (x, y_jum), j, 240, 220, TURCOAZ, 130)
    # ce rămâne trece la dreapta
    for i in range(2):
        a = (xs[i] + 170, y_inj + 60)
        b = (xs[i + 1] - 185, y_inj - 40)
        sageata(d, a, b, ROZ, 10, 30)
        text(d, ((a[0] + b[0]) / 2, y_inj + 130), "rămâne 1", 50, ROZ, bold=True)
    expl = ("jumătate din 3 e 1, rămâne 1", "jumătate din 17 e 8, rămâne 1", "jumătate din 12 e 6")
    for x, t in zip(xs, expl):
        text(d, (x, y_jum + 170), t, 46, MOV)
    text(d, (1754, 1960), "Jumătatea lui 372 e 186.", 96, MOV, bold=True)
    text(d, (1754, 2130), "Verific prin dublare: 186 + 186 = 372", 64, GRI)
    subsol(d, 3508, 2480)
    return img


def scara():
    """372 ÷ 4 și 616 ÷ 8: la fiecare treaptă se înjumătățesc ambele numere, iar rezultatul rămâne același."""
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Scara înjumătățirilor", 120, MOV, bold=True)
    text(d, (1754, 285), "Înjumătățesc ambele numere: rezultatul rămâne același", 60, GRI)
    lat, inalt = 620, 230
    degete = ("1 deget", "2 degete", "3 degete")

    def coloana(cx, trepte, col, ys):
        for i, (y, t) in enumerate(zip(ys, trepte)):
            ultima = i == len(trepte) - 1
            cutie(d, (cx, y), t, lat, inalt, MOV if i == 0 else col, 110, GRI_DESCHIS if ultima else ALB)
        for i in range(len(trepte) - 1):
            sageata_vert(d, cx, ys[i] + inalt / 2 + 15, ys[i + 1] - inalt / 2 - 15, col, 12, 30)
            ym = (ys[i] + ys[i + 1]) / 2
            text(d, (cx + 80, ym - 30), "jumătate", 52, col, bold=True, ancora="lm")
            text(d, (cx + 80, ym + 40), degete[i], 46, col, ancora="lm")

    ys4 = (620, 1130, 1640)
    coloana(1000, ("372 ÷ 4", "186 ÷ 2", "93"), ROZ, ys4)
    text(d, (1000, 1830), "372 ÷ 4 = 93", 84, ROZ, bold=True)
    ys8 = (560, 1010, 1460, 1910)
    coloana(2460, ("616 ÷ 8", "308 ÷ 4", "154 ÷ 2", "77"), TURCOAZ, ys8)
    text(d, (2460, 2110), "616 ÷ 8 = 77", 84, TURCOAZ, bold=True)
    text(d, (1754, 2290), "La ÷ 4 înjumătățesc de două ori. La ÷ 8, de trei ori.", 64, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def cat_si_rest():
    """375 ÷ 4: câtul din două înjumătățiri, restul din dublarea înapoi."""
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Câtul și restul: 375 ÷ 4", 120, MOV, bold=True)
    text(d, (1754, 285), "Câtul îl dau înjumătățirile. Restul îl aflu dublând înapoi.", 60, GRI)
    ys = (640, 1100, 1560)
    # stânga: câtul
    cx = 1000
    text(d, (cx, 470), "1. Câtul", 72, ROZ, bold=True)
    for i, (y, t) in enumerate(zip(ys, ("375", "187", "93"))):
        cutie(d, (cx, y), t, 400, 220, MOV if i == 0 else ROZ, 120, GRI_DESCHIS if i == 2 else ALB)
    for i in range(2):
        sageata_vert(d, cx, ys[i] + 125, ys[i + 1] - 125, ROZ, 12, 30)
        ym = (ys[i] + ys[i + 1]) / 2
        text(d, (cx + 70, ym - 30), "jumătate", 52, ROZ, bold=True, ancora="lm")
        text(d, (cx + 70, ym + 40), "las 1 deoparte", 46, GRI, ancora="lm")
    text(d, (cx, 1790), "Câtul e 93.", 72, ROZ, bold=True)
    # dreapta: restul
    cx = 2500
    text(d, (cx, 470), "2. Restul", 72, TURCOAZ, bold=True)
    ys_d = (1560, 1100, 640)
    for i, (y, t) in enumerate(zip(ys_d, ("93", "186", "372"))):
        cutie(d, (cx, y), t, 400, 220, TURCOAZ, 120)
    for i in range(2):
        sageata_vert(d, cx, ys_d[i] - 125, ys_d[i + 1] + 125, TURCOAZ, 12, 30)
        ym = (ys_d[i] + ys_d[i + 1]) / 2
        text(d, (cx + 70, ym), "dublez", 52, TURCOAZ, bold=True, ancora="lm")
    text(d, (cx, 1790), "375 − 372 = 3. Restul e 3.", 72, TURCOAZ, bold=True)
    text(d, (1754, 2040), "Nu aduna ce ai lăsat deoparte: 1 și 1 fac 2, dar restul e 3.", 60, ROZ, bold=True)
    text(d, (1754, 2200), "Verific: 4 × 93 + 3 = 375", 64, GRI)
    subsol(d, 3508, 2480)
    return img


def rand(d, x, y, bucati, px=60):
    """Un rând de fișă: textele se scriu, None devine o linie goală de completat."""
    f = font(px)
    for b in bucati:
        if b is None:
            linie(d, (x + 10, y + 34), (x + 190, y + 34), MOV, 4)
            x += 200
        else:
            text(d, (x, y), b, px, MOV, ancora="lm")
            x += f.getlength(b) / S
    return x


FISA_1 = (372, 594, 736, 918)
FISA_2 = (96, 188, 372, 516)
FISA_3 = (216, 616, 792, 488)
FISA_4 = ((374, 4, 2), (528, 8, 3), (340, 8, 3), (452, 4, 2))
FISA_5 = (375, 238, 507)


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Împart la 4 și la 8", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 60, MOV, ancora="lm")

    text(d, (160, 450), "1. Înjumătățește de la stânga. Ce rămâne trece la dreapta.", 58, MOV, bold=True, ancora="lm")
    for i, n in enumerate(FISA_1):
        rand(d, 220 + (i % 2) * 1060, 570 + (i // 2) * 120, [f"Jumătatea lui {n} = ", None])

    text(d, (160, 870), "2. Împarte la 4: înjumătățește de două ori.", 58, MOV, bold=True, ancora="lm")
    for i, n in enumerate(FISA_2):
        rand(d, 220, 990 + i * 120, [f"{n} ÷ 4:   {n} → ", None, " → ", None])

    text(d, (160, 1540), "3. Împarte la 8: înjumătățește de trei ori.", 58, MOV, bold=True, ancora="lm")
    for i, n in enumerate(FISA_3):
        rand(d, 220, 1660 + i * 120, [f"{n} ÷ 8:   {n} → ", None, " → ", None, " → ", None])

    text(d, (160, 2210), "4. Iese exact? Încercuiește da sau nu.", 58, MOV, bold=True, ancora="lm")
    text(d, (220, 2300), "Dacă trebuie să înjumătățești un număr impar, nu iese exact.", 50, GRI, ancora="lm")
    for i, (a, b, pasi) in enumerate(FISA_4):
        y = 2410 + i * 120
        rand(d, 220, y, [f"{a} ÷ {b}:   {a} → ", None] + [" → ", None] * (pasi - 1))
        text(d, (2000, y), "da", 60, MOV, ancora="mm")
        text(d, (2200, y), "nu", 60, MOV, ancora="mm")

    text(d, (160, 2960), "5. Câtul și restul. Dublează câtul înapoi ca să afli restul.", 58, MOV, bold=True, ancora="lm")
    for i, n in enumerate(FISA_5):
        rand(d, 220, 3080 + i * 110, [f"{n} ÷ 4:   câtul ", None, "   restul ", None])
    subsol(d, 2480, 3508)
    return img


# Jocul „Duelul cu abacul”: numere de trei cifre care se împart exact la 8, câtul impar (trei înjumătățiri întregi).
DUEL = [104, 136, 152, 168, 184, 216, 232, 248, 264, 296, 312, 328, 344, 376, 392, 424, 456, 472, 504, 536]


def verifica():
    for n in FISA_1:
        assert n % 2 == 0
    for n in FISA_2:
        assert n % 4 == 0
    for n in FISA_3:
        assert n % 8 == 0
    for n in FISA_5:
        assert n % 4 != 0
    assert len(DUEL) == 20 and len(set(DUEL)) == 20
    for n in DUEL:
        assert n % 8 == 0 and n > 80 and (n // 8) % 2 == 1, n


def cartonasele():
    verifica()
    numere = DUEL[:]
    random.Random(302).shuffle(numere)
    return cartonase(numere, 200, MOV)


def raspunsuri():
    """Tipărește răspunsurile, pentru ghid."""
    print("1:", [(n, n // 2) for n in FISA_1])
    print("2:", [(n, n // 2, n // 4) for n in FISA_2])
    print("3:", [(n, n // 2, n // 4, n // 8) for n in FISA_3])
    for a, b, p in FISA_4:
        pasi, x = [], a
        for _ in range(p):
            if x % 2:
                break
            x //= 2
            pasi.append(x)
        print("4:", a, b, pasi, "da" if a % b == 0 else "nu")
    print("5:", [(n, n // 2, n // 4, n % 4) for n in FISA_5])
    print("duel:", [(n, n // 8) for n in sorted(DUEL)])


if __name__ == "__main__":
    verifica()
    raspunsuri()
    n = "3.02 - "
    salveaza([jumatatea_de_la_stanga()], IESIRE / (n + "1 Jumatatea lui 372, de la stanga"))
    salveaza([scara()], IESIRE / (n + "2 Scara injumatatirilor"))
    salveaza([cat_si_rest()], IESIRE / (n + "3 Catul si restul, 375 impartit la 4"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, impart la 4 si la 8"))
    salveaza(cartonasele(), IESIRE / (n + "5 Cartonase pentru Duelul cu abacul"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
