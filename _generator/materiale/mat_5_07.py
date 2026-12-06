"""Materialele de printat pentru ghidul 5.07 - Triplete pitagorice.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_5_07.py``.
Scrie în `Ghiduri de predare/Treapta 5/5.07 - Triplete pitagorice/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 5"
          / "5.07 - Triplete pitagorice" / "Materiale")

# Nuanțe deschise pentru umplerea pătratelor (desenate doar aici, desen.py rămâne neatins).
TURCOAZ_DESCHIS = "#CCEAEE"
PORTOCALIU_DESCHIS = "#FDE6C2"
ROZ_DESCHIS = "#F9D0DF"
MOV_DESCHIS = "#D4D5E6"
GRILA = "#D9DAE6"


def latime(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def poligon(d, puncte, umplere=None, contur=MOV, grosime=6):
    d.polygon([(x * S, y * S) for x, y in puncte], fill=umplere)
    if contur:
        for a, b in zip(puncte, puncte[1:] + puncte[:1]):
            linie(d, a, b, contur, grosime)


def sageata(d, a, b, col, grosime=12, varf=40):
    linie(d, a, b, col, grosime)
    ux, uy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    p1 = (b[0] + ux * varf, b[1] + uy * varf)
    p2 = (b[0] - uy * varf * 0.6, b[1] + ux * varf * 0.6)
    p3 = (b[0] + uy * varf * 0.6, b[1] - ux * varf * 0.6)
    d.polygon([(p[0] * S, p[1] * S) for p in (p1, p2, p3)], fill=col)


def triunghiul_345():
    """Triunghiul cu catetele 3 și 4 pe pătrățele, cu pătratele de pe laturi.

    Pătratul de pe latura lungă e desfăcut în patru triunghiuri (fiecare jumătate dintr-un dreptunghi 3 × 4,
    deci 6 pătrățele) și un pătrățel la mijloc: 4 × 6 + 1 = 25.
    """
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Triunghiul 3, 4, 5 pe pătrățele", 112, MOV, bold=True)
    text(d, (1754, 285), "Pătratul de pe latura lungă are cât celelalte două la un loc", 58, GRI)
    u = 160
    ax, ay = 680, 1540  # colțul drept al triunghiului

    def p(x, y):
        return (ax + x * u, ay + y * u)

    # grila de fundal, ca foaia de caiet
    for x in range(-3, 8):
        linie(d, p(x, -7), p(x, 4), GRILA, 3)
    for y in range(-7, 5):
        linie(d, p(-3, y), p(7, y), GRILA, 3)
    # pătratul de pe latura 3 (stânga) și de pe latura 4 (jos), cu pătrățelele lor
    poligon(d, [p(-3, -3), p(0, -3), p(0, 0), p(-3, 0)], TURCOAZ_DESCHIS, None)
    poligon(d, [p(0, 0), p(4, 0), p(4, 4), p(0, 4)], PORTOCALIU_DESCHIS, None)
    for k in range(-3, 1):
        linie(d, p(k, -3), p(k, 0), TURCOAZ, 4)
        linie(d, p(-3, k), p(0, k), TURCOAZ, 4)
    for k in range(0, 5):
        linie(d, p(k, 0), p(k, 4), PORTOCALIU, 4)
        linie(d, p(0, k), p(4, k), PORTOCALIU, 4)
    poligon(d, [p(-3, -3), p(0, -3), p(0, 0), p(-3, 0)], None, TURCOAZ, 10)
    poligon(d, [p(0, 0), p(4, 0), p(4, 4), p(0, 4)], None, PORTOCALIU, 10)
    text(d, p(-1.5, -1.5), "9", 120, TURCOAZ, bold=True)
    text(d, p(2, 2), "16", 120, PORTOCALIU, bold=True)
    # pătratul de pe latura 5, desfăcut: patru triunghiuri și pătrățelul din mijloc
    B, C, D, E = (0, -3), (4, 0), (7, -4), (3, -7)
    bucati = [(B, C, (4, -3)), (C, D, (4, -4)), (D, E, (3, -4)), (E, B, (3, -3))]
    for a, b, c in bucati:
        poligon(d, [p(*a), p(*b), p(*c)], ROZ_DESCHIS, ROZ, 6)
        cx, cy = (a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3
        text(d, p(cx, cy), "6", 90, ROZ, bold=True)
    poligon(d, [p(3, -4), p(4, -4), p(4, -3), p(3, -3)], MOV_DESCHIS, MOV, 6)
    text(d, p(3.5, -3.5), "1", 70, MOV, bold=True)
    poligon(d, [p(*B), p(*C), p(*D), p(*E)], None, ROZ, 10)
    # triunghiul
    poligon(d, [p(0, 0), p(0, -3), p(4, 0)], ALB, MOV, 14)
    linie(d, p(0, -0.35), p(0.35, -0.35), MOV, 6)
    linie(d, p(0.35, -0.35), p(0.35, 0), MOV, 6)
    text(d, p(0.45, -1.7), "3", 80, MOV, bold=True)
    text(d, p(2.2, -0.45), "4", 80, MOV, bold=True)
    text(d, p(1.75, -1.25), "5", 80, MOV, bold=True)
    # explicația din dreapta
    x = 2080
    randuri = [
        ("3 × 3 = 9", TURCOAZ, 96, True),
        ("4 × 4 = 16", PORTOCALIU, 96, True),
        ("", MOV, 30, False),
        ("Pătratul strâmb:", ROZ, 64, True),
        ("4 triunghiuri de câte 6", MOV, 60, False),
        ("și 1 pătrățel la mijloc", MOV, 60, False),
        ("", MOV, 16, False),
        ("4 × 6 + 1 = 25", ROZ, 96, True),
        ("", MOV, 50, False),
        ("9 + 16 = 25", MOV, 124, True),
    ]
    y = 640
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.7)
    text(d, (x, y + 30), "Fiecare triunghi roz e jumătate", 52, GRI, ancora="lm")
    text(d, (x, y + 110), "dintr-un dreptunghi de 3 pe 4.", 52, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def fabrica():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Fabrica de triplete", 116, MOV, bold=True)
    text(d, (1754, 285), "Alegi două numere, m mai mare decât n", 62, GRI)
    cutii = [(TURCOAZ, "m × m − n × n"), (PORTOCALIU, "2 × m × n"), (ROZ, "m × m + n × n")]
    for i, (col, t) in enumerate(cutii):
        x = 330 + i * 1000
        dreptunghi(d, (x, 420), (x + 850, 600), col, None, 10, 40)
        text(d, (x + 425, 510), t, 72, col, bold=True)
    # tabelul exemplelor
    xs = [330, 630, 930, 1330, 1730, 2130]  # m, n, trei numere, apoi nota
    cap = [("m", MOV), ("n", MOV), ("primul", TURCOAZ), ("al doilea", PORTOCALIU), ("al treilea", ROZ)]
    y0, h = 720, 190
    for i, (t, col) in enumerate(cap):
        text(d, ((xs[i] + (xs[i + 1] if i + 1 < len(xs) else xs[i] + 300)) / 2, y0 + 70), t, 58, col, bold=True)
    linie(d, (xs[0], y0 + 140), (3180, y0 + 140), MOV, 6)
    randuri = [
        (2, 1, 3, 4, 5, ""),
        (3, 2, 5, 12, 13, ""),
        (4, 1, 15, 8, 17, "Cel mare e mereu al treilea."),
        (4, 3, 7, 24, 25, ""),
        (3, 1, 8, 6, 10, "(4, 3, 5) de două ori: m și n impare."),
    ]
    for r, (m, n, a, b, c, nota) in enumerate(randuri):
        y = y0 + 140 + h * r + h / 2
        if r:
            linie(d, (xs[0], y - h / 2), (3180, y - h / 2), GRI_DESCHIS, 4)
        for i, (v, col) in enumerate([(m, MOV), (n, MOV), (a, TURCOAZ), (b, PORTOCALIU), (c, ROZ)]):
            text(d, ((xs[i] + xs[i + 1]) / 2, y), str(v), 92, col, bold=True)
        if nota:
            text(d, (xs[5] + 60, y), nota, 50, GRI, ancora="lm")
    text(d, (1754, 2020), "Verifici mereu: 3 × 3 + 4 × 4 = 5 × 5", 80, VERDE, bold=True)
    text(d, (1754, 2160), "m = 2 și n = 1:  4 − 1 = 3;  2 × 2 × 1 = 4;  4 + 1 = 5", 60, MOV)
    subsol(d, 3508, 2480)
    return img


def tabelul_patratelor():
    img, d = pagina(A4_PORT)
    text(d, (1240, 200), "Tabelul pătratelor", 110, MOV, bold=True)
    text(d, (1240, 330), "17² înseamnă 17 × 17", 60, GRI)
    x0, lat = 140, 440
    y0, h = 470, 280
    for col in range(5):
        x = x0 + col * lat
        if col:
            linie(d, (x, y0 - 20), (x, y0 + 10 * h - 60), GRI_DESCHIS, 4)
        for r in range(10):
            n = col * 10 + r + 1
            y = y0 + r * h + 100
            text(d, (x + 185, y), f"{n}² =", 58, GRI, bold=True, ancora="rm")
            text(d, (x + 205, y), str(n * n), 70, MOV, bold=True, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Triplete pitagorice", 104, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 56, MOV, ancora="lm")
    # A
    text(d, (160, 450), "A. E triplet? Încercuiește da sau nu.", 58, MOV, bold=True, ancora="lm")
    a = ["(9, 12, 15)", "(7, 9, 12)", "(13, 5, 12)", "(11, 12, 16)", "(12, 35, 37)"]
    for i, t in enumerate(a):
        y = 550 + i * 95
        text(d, (220, y), f"{i + 1}.  {t}", 58, MOV, ancora="lm")
        text(d, (1000, y), "da", 58, MOV, bold=True, ancora="lm")
        text(d, (1180, y), "nu", 58, MOV, bold=True, ancora="lm")
    # B
    text(d, (160, 1100), "B. Completează numărul care lipsește.", 58, MOV, bold=True, ancora="lm")
    b = ["( ___ , 16, 20)", "(15, ___ , 39)", "(24, 32, ___ )", "(14, 48, ___ )"]
    for i, t in enumerate(b):
        y = 1200 + i * 95
        text(d, (220, y), f"{i + 1}.  {t}", 58, MOV, ancora="lm")
    # C
    text(d, (160, 1660), "C. Fabrica de triplete", 58, MOV, bold=True, ancora="lm")
    text(d, (160, 1750), "Arunci două zaruri: numărul mare e m, cel mic e n.", 50, MOV, ancora="lm")
    text(d, (160, 1825), "Dacă ies la fel, mai arunci o dată. Vecinul verifică.", 50, MOV, ancora="lm")
    xs = [160, 360, 560, 1020, 1480, 1940, 2320]
    cap = ["m", "n", "m × m − n × n", "2 × m × n", "m × m + n × n", "verificat"]
    y0, hc, h = 1910, 130, 170
    dreptunghi(d, (xs[0], y0), (xs[-1], y0 + hc + 7 * h), MOV, None, 6, 10)
    for i, t in enumerate(cap):
        text(d, ((xs[i] + xs[i + 1]) / 2, y0 + hc / 2), t, 42, MOV, bold=True)
    linie(d, (xs[0], y0 + hc), (xs[-1], y0 + hc), MOV, 6)
    for r in range(1, 7):
        linie(d, (xs[0], y0 + hc + r * h), (xs[-1], y0 + hc + r * h), GRI, 3)
    for x in xs[1:-1]:
        linie(d, (x, y0), (x, y0 + hc + 7 * h), GRI, 3)
    text(d, (160, 3330), "Verific: primul × primul + al doilea × al doilea = al treilea × al treilea", 44, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def combinarea():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Două triplete fac un al treilea", 112, MOV, bold=True)
    text(d, (1754, 285), "Scrii tripletele unul sub altul: vertical și încrucișat", 58, GRI)
    panouri = [
        (140, TURCOAZ, "Primul număr", "vertical, apoi scazi",
         ["4 × 12 = 48", "3 × 5 = 15", "48 − 15 = 33"], "33"),
        (1224, PORTOCALIU, "Al doilea număr", "încrucișat, apoi aduni",
         ["3 × 12 = 36", "4 × 5 = 20", "36 + 20 = 56"], "56"),
        (2308, ROZ, "Al treilea număr", "vertical, ultima coloană",
         ["5 × 13 = 65", "", ""], "65"),
    ]
    for k, (x, col, titlu, sub, calc, rez) in enumerate(panouri):
        dreptunghi(d, (x, 420), (x + 1060, 1900), col, None, 10, 40)
        text(d, (x + 530, 520), titlu, 70, col, bold=True)
        text(d, (x + 530, 610), sub, 50, GRI)
        cx = [x + 270, x + 530, x + 800]
        y1, y2 = 780, 1080
        for i, (a, b) in enumerate([(3, 5), (4, 12), (5, 13)]):
            activ = (k == 0 and i < 2) or (k == 1 and i < 2) or (k == 2 and i == 2)
            c = MOV if activ else GRI_DESCHIS
            text(d, (cx[i], y1), str(a), 100, c, bold=True)
            text(d, (cx[i], y2), str(b), 100, c, bold=True)
        if k == 0:
            linie(d, (cx[0], y1 + 70), (cx[0], y2 - 70), col, 12)
            linie(d, (cx[1], y1 + 70), (cx[1], y2 - 70), col, 12)
        elif k == 1:
            linie(d, (cx[0] + 50, y1 + 60), (cx[1] - 60, y2 - 60), col, 12)
            linie(d, (cx[1] - 60, y1 + 60), (cx[0] + 50, y2 - 60), col, 12)
        else:
            linie(d, (cx[2], y1 + 70), (cx[2], y2 - 70), col, 12)
        yy = 1260
        for t in calc:
            if t:
                text(d, (x + 530, yy), t, 66, MOV, bold=True)
            yy += 115
        text(d, (x + 530, 1780), rez, 120, col, bold=True)
    text(d, (1754, 2050), "(3, 4, 5) cu (5, 12, 13) dau (33, 56, 65)", 84, MOV, bold=True)
    text(d, (1754, 2200), "Verificare: 1089 + 3136 = 4225, adică 65 × 65", 60, VERDE, bold=True)
    subsol(d, 3508, 2480)
    return img


if __name__ == "__main__":
    n = "5.07 - "
    salveaza([triunghiul_345()], IESIRE / (n + "1 Triunghiul 3, 4, 5 pe patratele"))
    salveaza([fabrica()], IESIRE / (n + "2 Fabrica de triplete"))
    salveaza([tabelul_patratelor()], IESIRE / (n + "3 Tabelul patratelor de la 1 la 50"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, triplete pitagorice"))
    salveaza([combinarea()], IESIRE / (n + "5 Combinarea a doua triplete"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
