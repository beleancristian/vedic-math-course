"""Materialele de printat pentru ghidul 5.06 - Sisteme de două ecuații.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_5_06.py``.
Scrie în `Ghiduri de predare/Treapta 5/5.06 - Sisteme de doua ecuatii/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, TURCOAZ, VERDE,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 5"
          / "5.06 - Sisteme de doua ecuatii" / "Materiale")


def rand(d, x0, y, bucati, px=100):
    """Scrie o ecuație pe coloane fixe, ca termenii să stea unii sub alții.

    bucati: listă de (x relativ, text, culoare); textul e aliniat la dreapta pe acel x.
    """
    for dx, t, col in bucati:
        if t:
            text(d, (x0 + dx, y), t, px, col, bold=True, ancora="rm")


# coloanele unei ecuații: termenul cu x, semnul, termenul cu y, egalul, numărul
C = [230, 330, 450, 560, 800]


def suma_si_diferenta():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Adun ecuațiile, apoi le scad", 116, MOV, bold=True)
    text(d, (1754, 300), "Două numere: împreună fac 12, iar unul e cu 4 mai mare decât celălalt", 58, GRI)

    for x0, semn, titlu, rez, col in ((300, "+", "Le adun: y dispare", ("2x", "", "", "=", "16"), TURCOAZ),
                                      (1950, "−", "Le scad: x dispare", ("", "", "2y", "=", "8"), PORTOCALIU)):
        text(d, (x0 + 560, 500), titlu, 72, col, bold=True)
        cx = MOV if semn == "+" else col
        cy = col if semn == "+" else MOV
        rand(d, x0, 700, [(C[0], "x", cx), (C[1], "+", cy), (C[2], "y", cy), (C[3], "=", MOV), (C[4], "12", MOV)])
        rand(d, x0, 860, [(C[0], "x", cx), (C[1], "−", cy), (C[2], "y", cy), (C[3], "=", MOV), (C[4], "4", MOV)])
        text(d, (x0 - 60, 780), semn, 130, col, bold=True)
        linie(d, (x0 + 40, 960), (x0 + 900, 960), MOV, 10)
        rand(d, x0, 1070, [(C[0] if rez[0] else C[2], rez[0] or rez[2], MOV), (C[3], "=", MOV), (C[4], rez[4], MOV)])
        if semn == "+":
            # +y și −y se anulează: le tai
            for yy in (700, 860):
                linie(d, (x0 + 268, yy + 40), (x0 + 470, yy - 40), col, 12)
            text(d, (x0 + 560, 1230), "x = 16 ÷ 2 = 8", 90, col, bold=True)
            text(d, (x0 + 560, 1350), "+y și −y se anulează", 56, GRI)
        else:
            # x − x = 0: le tai
            for yy in (700, 860):
                linie(d, (x0 + 150, yy + 45), (x0 + 260, yy - 45), col, 12)
            text(d, (x0 + 560, 1230), "y = 8 ÷ 2 = 4", 90, col, bold=True)
            text(d, (x0 + 560, 1350), "x scăzut din x nu mai lasă nimic", 56, GRI)

    dreptunghi(d, (400, 1520), (3108, 1860), GRI_DESCHIS, GRI_DESCHIS, 4, 40)
    text(d, (1754, 1620), "Pe scurt:  x = (12 + 4) ÷ 2 = 8     y = (12 − 4) ÷ 2 = 4", 76, MOV, bold=True)
    text(d, (1754, 1760), "x: jumătate din suma lor adunată cu diferența; y: jumătate din sumă minus diferența", 50, GRI)
    text(d, (1754, 2060), "Verific în AMBELE ecuații:  8 + 4 = 12  și  8 − 4 = 4", 80, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def tabel(d, x0, y0, randuri, folosite=(), gri=(), lat=225, inalt=150, px=80, antet_px=54):
    """Tabelul coeficienților, cu coloana lui x scrisă încă o dată la capăt.

    folosite: coloanele încadrate (culoare); gri: coloanele care nu intră în cruce.
    Întoarce centrele celulelor: centre[rand][coloana].
    """
    antet = ["x", "y", "liber", "x"]
    centre = [[None] * 4 for _ in randuri]
    for j, a in enumerate(antet):
        cx = x0 + j * lat + lat / 2
        text(d, (cx, y0 - 70), a, antet_px, GRI if j in gri else MOV, bold=j not in gri)
        if j in folosite:
            dreptunghi(d, (cx - 62, y0 - 10), (cx + 62, y0 + inalt * len(randuri) + 10),
                       folosite[j], None, 8, 26)
        for i, r in enumerate(randuri):
            cy = y0 + i * inalt + inalt / 2
            centre[i][j] = (cx, cy)
            text(d, (cx, cy), str(r[j]), px, GRI if j in gri else MOV, bold=True)
    # coloana repetată: o linie punctată discretă înaintea ei
    xs = x0 + 3 * lat
    for k in range(0, int(inalt * len(randuri)), 40):
        linie(d, (xs, y0 + k), (xs, y0 + k + 20), GRI, 4)
    return centre


def cruce(d, centre, a, b, col, px=80):
    """Liniile crucii între coloanele a și b, scurtate ca să nu atingă cifrele."""
    for (i1, i2) in ((0, 1), (1, 0)):
        p, q = centre[i1][a], centre[i2][b]
        dx, dy = q[0] - p[0], q[1] - p[1]
        f1, f2 = 0.32, 0.68
        linie(d, (p[0] + dx * f1, p[1] + dy * f1), (p[0] + dx * f2, p[1] + dy * f2), col, 10)


def crucea():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Crucea pentru sisteme", 116, MOV, bold=True)
    text(d, (1754, 270), "2x + 3y = 8   și   4x + 5y = 14", 76, MOV, bold=True)
    randuri = [(2, 3, 8, 2), (4, 5, 14, 4)]

    text(d, (1754, 390), "Scrii coeficienții în tabel, iar coloana lui x o scrii încă o dată la capăt.", 54, GRI)
    panouri = [
        ("1. Numitorul", "y și x", {1: TURCOAZ, 3: TURCOAZ}, (2,), (1, 3), TURCOAZ,
         "3 × 4 − 5 × 2", "= 12 − 10 = 2", "numitorul: 2"),
        ("2. Pentru x", "y și liber", {1: ROZ, 2: ROZ}, (0, 3), (1, 2), ROZ,
         "3 × 14 − 5 × 8", "= 42 − 40 = 2", "x = 2 ÷ 2 = 1"),
        ("3. Pentru y", "liber și x", {2: PORTOCALIU, 3: PORTOCALIU}, (0, 1), (2, 3), PORTOCALIU,
         "8 × 4 − 14 × 2", "= 32 − 28 = 4", "y = 4 ÷ 2 = 2"),
    ]
    for k, (titlu, sub, fol, gri, (a, b), col, calc1, calc2, rez) in enumerate(panouri):
        x0 = 200 + k * 1060
        dreptunghi(d, (x0, 490), (x0 + 980, 1880), GRI_DESCHIS, None, 6, 40)
        text(d, (x0 + 490, 580), titlu, 72, col, bold=True)
        text(d, (x0 + 490, 670), "coloanele " + sub, 50, GRI)
        centre = tabel(d, x0 + 40, 830, randuri, fol, gri)
        cruce(d, centre, a, b, col)
        text(d, (x0 + 490, 1300), calc1, 70, MOV, bold=True)
        text(d, (x0 + 490, 1420), calc2, 70, MOV, bold=True)
        text(d, (x0 + 490, 1620), rez, 84, col, bold=True)
        if k == 0:
            text(d, (x0 + 490, 1760), "același pentru x și pentru y", 46, GRI)

    text(d, (1754, 2010), "Crucea merge mereu la fel: sus din stânga ori jos din dreapta,", 60, MOV, bold=True)
    text(d, (1754, 2100), "minus jos din stânga ori sus din dreapta.", 60, MOV, bold=True)
    text(d, (1754, 2250), "Verific în ambele:  2 + 6 = 8  și  4 + 10 = 14", 70, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def care_drum():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Care drum alegi?", 116, MOV, bold=True)
    text(d, (1754, 285), "Te uiți întâi la coeficienți. Alegi drumul cel mai scurt.", 58, GRI)
    randuri = [
        ("x + y și x − y", "x + y = 15 și x − y = 7", "Suma și diferența", TURCOAZ),
        ("un termen e la fel în ambele", "3x + 4y = 19 și 5x + 4y = 29", "Le scazi", VERDE),
        ("aceiași coeficienți, schimbați", "5x + 3y = 29 și 3x + 5y = 27", "Le aduni, le scazi", PORTOCALIU),
        ("x-urile în raportul numerelor libere", "12x + 5y = 36 și 7x + 11y = 21", "y = 0", ROZ),
        ("nimic din toate", "2x + 3y = 8 și 4x + 5y = 14", "Crucea", MOV),
    ]
    text(d, (200, 440), "Ce vezi", 52, GRI, bold=True, ancora="lm")
    text(d, (1330, 440), "De exemplu", 52, GRI, bold=True, ancora="lm")
    text(d, (2700, 440), "Drumul", 52, GRI, bold=True, ancora="lm")
    y = 600
    for i, (semn, ex, drum, col) in enumerate(randuri, 1):
        dreptunghi(d, (150, y - 115), (3358, y + 115), GRI_DESCHIS, None, 5, 36)
        text(d, (230, y), f"{i}.", 66, col, bold=True, ancora="lm")
        text(d, (330, y), semn, 58, MOV, ancora="lm")
        text(d, (1330, y), ex, 62, MOV, bold=True, ancora="lm")
        text(d, (2700, y), drum, 66, col, bold=True, ancora="lm")
        y += 290
    text(d, (1754, 2140), "Nu ești sigur? Calculezi numitorul crucii. Dacă iese 0, sistemul nu are un singur răspuns.", 56, ROZ, bold=True)
    text(d, (1754, 2250), "La orice drum: pui x și y înapoi în AMBELE ecuații.", 56, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def fisa_crucii():
    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Crucea mea", 104, MOV, bold=True)
    text(d, (160, 310), "Numele: ______________________", 56, MOV, ancora="lm")
    text(d, (160, 420), "Crucea: sus din stânga ori jos din dreapta, minus jos din stânga ori sus din dreapta.", 44, MOV, ancora="lm")
    text(d, (160, 490), "Numitorul: coloanele y și x.   Pentru x: y și liber.   Pentru y: liber și x.", 44, MOV, ancora="lm")
    for k in range(3):
        y0 = 620 + k * 950
        dreptunghi(d, (120, y0), (2360, y0 + 880), GRI, None, 5, 36)
        text(d, (190, y0 + 90), "Sistemul:  _________________________   și   _________________________", 48, MOV, ancora="lm")
        # tabelul gol, cu coloana lui x de două ori
        tx, ty, lat, inalt = 220, y0 + 260, 200, 130
        for j, a in enumerate(["x", "y", "liber", "x"]):
            text(d, (tx + j * lat + lat / 2, ty - 50), a, 48, MOV, bold=True)
        for i in range(2):
            for j in range(4):
                dreptunghi(d, (tx + j * lat + 10, ty + i * inalt + 10), (tx + (j + 1) * lat - 10, ty + (i + 1) * inalt - 10),
                           GRI, None, 4, 18)
        lx = 1150
        text(d, (lx, y0 + 250), "Numitorul:  ___ × ___ − ___ × ___ = ____", 46, MOV, ancora="lm")
        text(d, (lx, y0 + 380), "Pentru x:  ___ × ___ − ___ × ___ = ____", 46, MOV, ancora="lm")
        text(d, (lx, y0 + 470), "x = ____ ÷ ____ = ____", 46, MOV, ancora="lm")
        text(d, (lx, y0 + 600), "Pentru y:  ___ × ___ − ___ × ___ = ____", 46, MOV, ancora="lm")
        text(d, (lx, y0 + 690), "y = ____ ÷ ____ = ____", 46, MOV, ancora="lm")
        text(d, (190, y0 + 810), "Verific:  prima ecuație ____________   a doua ecuație ____________", 46, MOV, ancora="lm")
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "5.06 - "
    salveaza([suma_si_diferenta()], IESIRE / (n + "1 Adun ecuatiile, apoi le scad"))
    salveaza([crucea()], IESIRE / (n + "2 Crucea pentru sisteme"))
    salveaza([care_drum()], IESIRE / (n + "3 Care drum alegi"))
    salveaza([fisa_crucii()], IESIRE / (n + "4 Fisa copilului, crucea mea"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
