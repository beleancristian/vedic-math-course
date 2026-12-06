"""Materialele de printat pentru ghidul 2.06 - Unitățile fac zece (Ultimul totalizând zece).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_06.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.06 - Unitatile fac zece/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   abac, cartonase, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.06 - Unitatile fac zece" / "Materiale"


def latime(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def rand_colorat(d, x_centru, y, bucati, px, bold=True):
    """Un rând de text din bucăți colorate diferit, centrat pe x_centru. bucati: [(text, culoare), ...]."""
    total = sum(latime(t, px, bold) for t, _ in bucati)
    x = x_centru - total / 2
    for t, col in bucati:
        text(d, (x, y), t, px, col, bold=bold, ancora="lm")
        x += latime(t, px, bold)


def exemplu(d, y, a, b, stanga, dreapta, rezultat, eticheta_a, eticheta_b, oglinda=False):
    """Un exemplu lucrat pe o bandă orizontală: înmulțirea, tiparul, cele două căsuțe și rezultatul."""
    # înmulțirea, cu cifrele care fac tiparul colorate
    fa, ua, fb, ub = str(a)[:-1], str(a)[-1], str(b)[:-1], str(b)[-1]
    c_fata, c_unit = (ROZ, MOV) if oglinda else (MOV, TURCOAZ)
    rand_colorat(d, 700, y, [(fa, c_fata), (ua, c_unit), (" × ", GRI), (fb, c_fata), (ub, c_unit)], 190)
    text(d, (700, y + 170), eticheta_a, 54, ROZ if oglinda else MOV)
    text(d, (700, y + 250), eticheta_b, 54, MOV if oglinda else TURCOAZ)
    # săgeata spre căsuțe
    linie(d, (1260, y), (1400, y), GRI, 12)
    d.polygon([(1400 * S, (y - 36) * S), (1460 * S, y * S), (1400 * S, (y + 36) * S)], fill=GRI)
    # căsuța stângă și căsuța dreaptă
    dreptunghi(d, (1520, y - 150), (2200, y + 150), ROZ, None, 10, 36)
    text(d, (1860, y - 60), "stânga", 50, GRI)
    text(d, (1860, y + 50), stanga, 90, ROZ, bold=True)
    dreptunghi(d, (2260, y - 150), (2820, y + 150), TURCOAZ, None, 10, 36)
    text(d, (2540, y - 60), "dreapta, două cifre", 46, GRI)
    text(d, (2540, y + 50), dreapta, 90, TURCOAZ, bold=True)
    # rezultatul lipit
    st, dr = rezultat
    rand_colorat(d, 3110, y, [(st, ROZ), (dr, TURCOAZ)], 150)


def unitatile_fac_zece():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Unitățile fac zece", 120, MOV, bold=True)
    text(d, (1754, 300), "Aceeași cifră în față, iar unitățile fac 10", 60, GRI)
    exemplu(d, 700, 43, 47, "4 × 5 = 20", "3 × 7 = 21", ("20", "21"), "în față: 4 și 4, la fel", "3 + 7 = 10")
    linie(d, (300, 1250), (3208, 1250), GRI_DESCHIS, 6)
    exemplu(d, 1700, 41, 49, "4 × 5 = 20", "1 × 9 = 09", ("20", "09"), "în față: 4 și 4, la fel", "1 + 9 = 10")
    text(d, (1754, 2200), "Dreapta are mereu două cifre: 9 se scrie 09.", 68, TURCOAZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def oglinda():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Oglinda", 120, MOV, bold=True)
    text(d, (1754, 300), "Aceleași unități, iar cifrele din față fac 10", 60, GRI)
    exemplu(d, 700, 27, 87, "2 × 8 + 7 = 23", "7 × 7 = 49", ("23", "49"), "2 + 8 = 10", "unitățile: 7 și 7, la fel", oglinda=True)
    linie(d, (300, 1250), (3208, 1250), GRI_DESCHIS, 6)
    exemplu(d, 1700, 21, 81, "2 × 8 + 1 = 17", "1 × 1 = 01", ("17", "01"), "2 + 8 = 10", "unitățile: 1 și 1, la fel", oglinda=True)
    text(d, (1754, 2200), "În stânga adaugi o dată unitatea. Dreapta, tot două cifre.", 68, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pe abac: 43 × 47", 120, MOV, bold=True)
    text(d, (870, 420), "40 × 50", 60, GRI)
    text(d, (2610, 420), "43 × 47", 60, GRI)
    abac(d, 170, 520, (2, 0, 0, 0), "2000")
    x0 = 1910
    abac(d, x0, 520, (2, 0, 2, 1), "2021")
    # încadrăm ultimele două tije: acolo a venit 21
    dreptunghi(d, (x0 + 220 + 2 * 320 - 150, 540), (x0 + 220 + 3 * 320 + 150, 1700), ROZ, None, 10, 30)
    linie(d, (1600, 1100), (1790, 1100), ROZ, 16)
    d.polygon([(1790 * S, 1045 * S), (1870 * S, 1100 * S), (1790 * S, 1155 * S)], fill=ROZ)
    text(d, (1730, 990), "+ 21", 80, ROZ, bold=True)
    text(d, (1754, 2170), "43 × 47 e 40 × 50, adică 2000, și încă 3 × 7 = 21.", 72, MOV, bold=True)
    text(d, (1754, 2280), "Cele 21 stau pe ultimele două tije: dreapta are mereu două cifre.", 60, ROZ)
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Unitățile fac zece", 110, MOV, bold=True)
    text(d, (160, 350), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 480), "1. Are tipar? Aceeași cifră în față și unitățile fac 10.", 52, MOV, ancora="lm")
    text(d, (160, 560), "    Încercuiește DA sau NU.", 52, MOV, ancora="lm")
    text(d, (160, 640), "2. Dacă are, completează stânga, dreapta și rezultatul.", 52, MOV, ancora="lm")
    # capul tabelului
    y = 790
    for x, t in ((330, "înmulțirea"), (800, "are tipar?"), (1260, "stânga"), (1720, "dreapta"), (2130, "rezultatul")):
        text(d, (x, y), t, 46, GRI, bold=True)
    exercitii = ["63 × 67", "43 × 48", "26 × 24", "91 × 99", "52 × 57", "35 × 35", "72 × 78", "47 × 53"]
    y = 920
    for ex in exercitii:
        text(d, (330, y + 85), ex, 80, MOV, bold=True)
        text(d, (720, y + 85), "DA", 56, MOV, bold=True)
        text(d, (880, y + 85), "NU", 56, MOV, bold=True)
        dreptunghi(d, (1080, y), (1440, y + 170), MOV, None, 5, 20)
        dreptunghi(d, (1560, y), (1710, y + 170), MOV, None, 5, 20)
        dreptunghi(d, (1730, y), (1880, y + 170), MOV, None, 5, 20)
        dreptunghi(d, (1960, y), (2320, y + 170), MOV, None, 5, 20)
        y += 230
    # ajutorul pentru nivelul mediu
    y = 2850
    dreptunghi(d, (160, y - 80), (2320, 3380), GRI, None, 5, 30)
    text(d, (1240, y), "Ajutor pentru numerele de trei cifre: vecinii de la 10 la 20", 48, MOV, bold=True)
    vecini = [(n, n + 1) for n in range(10, 21)]
    for i, (a, b) in enumerate(vecini):
        col, rand = i // 4, i % 4
        text(d, (300 + col * 720, y + 120 + rand * 105), f"{a} × {b} = {a * b}", 56, MOV, ancora="lm")
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "2.06 - "
    salveaza([unitatile_fac_zece()], IESIRE / (n + "1 Unitatile fac zece, 43 ori 47"))
    salveaza([pe_abac()], IESIRE / (n + "2 Pe abac, 43 ori 47"))
    salveaza([oglinda()], IESIRE / (n + "3 Oglinda, 27 ori 87"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, are tipar"))
    sortare = ["43 × 47", "43 × 48", "25 × 25", "62 × 67", "34 × 36", "43 × 57", "71 × 79", "58 × 53",
               "58 × 52", "35 × 45", "29 × 21", "24 × 24", "83 × 87", "71 × 81", "14 × 16", "38 × 37",
               "96 × 94", "62 × 68", "55 × 55", "77 × 73"]
    joc = [43, 47, 62, 68, 85, 85, 41, 49, 36, 34, 71, 79, 53, 57, 94, 96, 22, 28, 15, 15]
    salveaza(cartonase(sortare, 130, MOV) + cartonase(joc, 300, ROZ),
             IESIRE / (n + "5 Cartonase, are tipar si Perechea de tipar"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
