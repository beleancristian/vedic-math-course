"""Materialele de printat pentru ghidul 1.04 - Toate din 9 și ultimul din 10.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_1_04.py``.
Scrie în `Ghiduri de predare/Treapta 1/1.04 - Toate din 9 si ultimul din 10/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ, VERDE,
                   abac, cartonase, dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 1" / "1.04 - Toate din 9 si ultimul din 10" / "Materiale"


def sageata(d, x1, x2, y, col=ROZ):
    linie(d, (x1, y), (x2, y), col, 18)
    d.polygon([(x2 * S, (y - 60) * S), ((x2 + 90) * S, y * S), (x2 * S, (y + 60) * S)], fill=col)


def grila(d, x, y, sus, mijloc, jos, cel=190, px=110, etichete=("iau din", "scad", "rămâne"), px_et=52):
    """Trei rânduri de căsuțe: din ce iei (9 sau 10), cifrele numărului scăzut, rezultatul.

    x, y: colțul din stânga sus al primei căsuțe. Un „" lasă căsuța goală; None nu desenează căsuța.
    """
    for r, (rand, eticheta) in enumerate(zip((sus, mijloc, jos), etichete)):
        yy = y + r * (cel + 40)
        if eticheta:
            text(d, (x - 40, yy + cel / 2), eticheta, px_et, GRI, ancora="rm")
        for i, v in enumerate(rand):
            if v is None:
                continue
            a, b = (x + i * (cel + 20), yy), (x + i * (cel + 20) + cel, yy + cel)
            if r == 0:
                col = ROZ if v == "10" else TURCOAZ
                dreptunghi(d, a, b, col, None, 8, 24)
                if v:
                    text(d, (a[0] + cel / 2, yy + cel / 2), v, px * 0.8, col, bold=True)
            elif r == 1:
                dreptunghi(d, a, b, MOV, None, 8, 24)
                if v:
                    text(d, (a[0] + cel / 2, yy + cel / 2), v, px, MOV, bold=True)
            else:
                dreptunghi(d, a, b, MOV, GRI_DESCHIS, 8, 24)
                if v:
                    text(d, (a[0] + cel / 2, yy + cel / 2), v, px, MOV, bold=True)
        if r == 1:
            linie(d, (x - 10, yy + cel + 20), (x + len(rand) * (cel + 20) - 10, yy + cel + 20), MOV, 8)


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pe abac: 1000 − 357 = 643", 120, MOV, bold=True)
    abac(d, 130, 380, (1, 0, 0, 0), "1000")
    abac(d, 1978, 380, (0, 6, 4, 3), "643")
    sageata(d, 1580, 1840, 980)
    text(d, (1754, 830), "− 357", 100, ROZ, bold=True)
    text(d, (1754, 1110), "împrumut", 50, ROZ)
    text(d, (1754, 1175), "pe fiecare tijă", 50, ROZ)
    text(d, (1754, 2150), "3 și 6 fac 9  ·  5 și 4 fac 9  ·  7 și 3 fac 10", 80, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def regula():
    img, d = pagina(A4_LAT)
    text(d, (1754, 180), "Toate din 9 și ultimul din 10", 120, MOV, bold=True)
    text(d, (1754, 320), "1000 − 357: de la stânga la dreapta, fără împrumut", 64, GRI)
    text(d, (1060, 560), "1000 − 357", 110, MOV, bold=True)
    grila(d, 760, 720, ["9", "9", "10"], ["3", "5", "7"], ["6", "4", "3"], cel=230, px=140, px_et=60)
    text(d, (1060, 1640), "Verific: 643 + 357 = 1000", 84, VERDE, bold=True)
    x = 2230
    text(d, (x, 620), "Perechile lui 9", 84, TURCOAZ, bold=True, ancora="lm")
    y = 780
    for a in range(5):
        text(d, (x, y), f"{a} și {9 - a}", 76, TURCOAZ, bold=True, ancora="lm")
        y += 125
    text(d, (x, y + 80), "Perechile lui 10", 84, ROZ, bold=True, ancora="lm")
    text(d, (x, y + 220), "1 și 9, 2 și 8, 3 și 7,", 64, ROZ, ancora="lm")
    text(d, (x, y + 320), "4 și 6, 5 și 5", 64, ROZ, ancora="lm")
    text(d, (1754, 2060), "Fiecare cifră din 9. Ultima din 10.", 90, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def cu_zerouri():
    img, d = pagina(A4_LAT)
    text(d, (1754, 180), "Când apar zerouri", 120, MOV, bold=True)
    # stânga: 1000 − 57, zeroul pus în față
    text(d, (880, 420), "1000 − 57", 100, MOV, bold=True)
    text(d, (880, 540), "57 are două cifre: îi pun un 0 în față", 52, GRI)
    grila(d, 590, 700, ["9", "9", "10"], ["0", "5", "7"], ["9", "4", "3"], cel=200, px=120, px_et=54)
    text(d, (880, 1560), "0 din 9 dă 9", 70, TURCOAZ, bold=True)
    text(d, (880, 1700), "Verific: 943 + 57 = 1000", 70, VERDE, bold=True)
    linie(d, (1754, 400), (1754, 2000), GRI_DESCHIS, 8)
    # dreapta: 1000 − 350, zeroul de la final rămâne
    text(d, (2630, 420), "1000 − 350", 100, MOV, bold=True)
    text(d, (2630, 540), "Zeroul de la final rămâne zero", 52, GRI)
    grila(d, 2340, 700, ["9", "10", None], ["3", "5", "0"], ["6", "5", "0"], cel=200, px=120, px_et=54)
    text(d, (2630, 1560), "Ultima cifră care nu e zero: din 10", 62, ROZ, bold=True)
    text(d, (2630, 1700), "Verific: 650 + 350 = 1000", 70, VERDE, bold=True)
    text(d, (1754, 2150), "Câte zerouri are numărul rotund, atâtea cifre scriu dedesubt.", 68, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def de_la_5000():
    img, d = pagina(A4_LAT)
    text(d, (1754, 180), "Când scad din 5000", 120, MOV, bold=True)
    text(d, (1754, 380), "5000 − 2347", 110, MOV, bold=True)
    x = 300
    randuri = [
        ("5000 e 4000 și încă 1000.", MOV, 80, True),
        ("", MOV, 30, False),
        ("Miile: 4 − 2 = 2", TURCOAZ, 80, True),
        ("Din 1000 scad 347 cu regula: 653", ROZ, 80, True),
        ("", MOV, 30, False),
        ("Rezultatul: 2653", MOV, 100, True),
        ("Verific: 2653 + 2347 = 5000", VERDE, 80, True),
    ]
    y = 640
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.9)
    grila(d, 2250, 700, ["4", "9", "9", "10"], ["2", "3", "4", "7"], ["2", "6", "5", "3"], cel=190, px=110, px_et=52)
    text(d, (2640, 1550), "Prima cifră o iei din 4, nu din 5", 60, TURCOAZ, bold=True)
    text(d, (2640, 1650), "5 − 2 − 1 = 2", 60, TURCOAZ, bold=True)
    text(d, (1754, 2150), "Cifra din față scade cu 1 în plus. Restul merge cu regula.", 72, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


FISA = [
    ("100 − 43", ["4", "3"]),
    ("100 − 68", ["6", "8"]),
    ("1000 − 357", ["3", "5", "7"]),
    ("1000 − 482", ["4", "8", "2"]),
    ("1000 − 57", ["", "", ""]),
    ("1000 − 350", ["", "", ""]),
    ("1000 − 709", ["", "", ""]),
    ("10000 − 4812", ["", "", "", ""]),
]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Toate din 9 și ultimul din 10", 100, MOV, bold=True)
    text(d, (160, 340), "Numele: ______________________", 56, MOV, ancora="lm")
    text(d, (160, 460), "1. Scrie în căsuțele de sus din ce iei fiecare cifră: 9 sau 10.", 50, MOV, ancora="lm")
    text(d, (160, 540), "2. Scrie rezultatul în căsuțele gri. Verifică cu o adunare.", 50, MOV, ancora="lm")
    text(d, (160, 620), "La exercițiile 5-8 scrii tu și numărul pe care îl scazi.", 50, MOV, ancora="lm")
    for i, (enunt, cifre) in enumerate(FISA):
        col, rand = i % 2, i // 2
        x0, y0 = 120 + col * 1140, 720 + rand * 680
        text(d, (x0, y0 + 40), f"{i + 1}. {enunt}", 64, MOV, bold=True, ancora="lm")
        grila(d, x0 + 250, y0 + 110, [""] * len(cifre), cifre, [""] * len(cifre), cel=120, px=76,
              etichete=("din", "scad", "rămâne"), px_et=40)
        text(d, (x0, y0 + 605), "Verific: _____ + _____ = _____", 46, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def bancnote():
    img, d = pagina(A4_PORT)
    for i, val in enumerate(("100", "100", "1000", "1000")):
        y = 170 + i * 800
        col = MOV if val == "100" else ROZ
        dreptunghi(d, (180, y), (2300, y + 700), col, None, 10, 40)
        dreptunghi(d, (240, y + 60), (2240, y + 640), GRI_DESCHIS, None, 4, 30)
        text(d, (1240, y + 330), f"{val} lei", 240, col, bold=True)
        text(d, (330, y + 140), val, 80, col, bold=True, ancora="lm")
        text(d, (2150, y + 560), val, 80, col, bold=True, ancora="rm")
        text(d, (1240, y + 560), "bancnotă de joc · Casierul fulger", 44, GRI)
    text(d, (1240, 3440), "Se decupează pe conturul colorat.", 40, GRI)
    return img


if __name__ == "__main__":
    n = "1.04 - "
    salveaza([pe_abac()], IESIRE / (n + "1 Pe abac, 1000 minus 357"))
    salveaza([regula()], IESIRE / (n + "2 Toate din 9 si ultimul din 10"))
    salveaza([cu_zerouri()], IESIRE / (n + "3 Cand apar zerouri"))
    salveaza([de_la_5000()], IESIRE / (n + "4 Cand scad din 5000"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului"))
    suta = [43, 68, 25, 37, 81, 56, 19, 74, 62, 88, 14, 93, 47, 36, 59, 72, 28, 65, 91, 33]
    mie = [357, 482, 125, 648, 736, 219, 584, 863, 947, 312, 575, 268, 691, 434, 856, 723, 189, 396, 541, 917]
    salveaza(cartonase(suta, 280, MOV) + cartonase(mie, 210, ROZ) + [bancnote()],
             IESIRE / (n + "6 Cartonase si bancnote pentru Casierul fulger"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
