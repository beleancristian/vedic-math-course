"""Materialele de printat pentru ghidul 1.01 - Cercul celor zece puncte.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_1_01.py``.
Scrie în `Ghiduri de predare/Treapta 1/1.01 - Cercul celor zece puncte/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   abac, cartonase, cerc, dreptunghi, linie, pagina, punct_pe_cerc, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 1" / "1.01 - Cercul celor zece puncte" / "Materiale"
PERECHI = {1: ROZ, 2: PORTOCALIU, 3: TURCOAZ, 4: VERDE}


def culoare(k):
    k = k % 10
    if k in (0, 5):
        return MOV
    return PERECHI[min(k, 10 - k)]


def cercul_celor_zece():
    img, d = pagina(A4_LAT)
    text(d, (1754, 190), "Cercul celor zece puncte", 120, MOV, bold=True)
    text(d, (1754, 330), "Perechile care fac 10 stau față în față", 64, GRI)
    c, r = (1400, 1360), 780
    cerc(d, c, r, GRI_DESCHIS, grosime=10)
    for k, col in PERECHI.items():
        linie(d, punct_pe_cerc(c, r, k), punct_pe_cerc(c, r, 10 - k), col, 16)
    for k in range(1, 11):
        p = punct_pe_cerc(c, r, k)
        cerc(d, p, 62, culoare(k), culoare(k), 4)
        e = punct_pe_cerc(c, r + 150, k)
        text(d, e, str(k), 100, culoare(k), bold=True)
    y = 760
    for k in (1, 2, 3, 4):
        text(d, (2560, y), f"{k} + {10 - k} = 10", 96, PERECHI[k], bold=True, ancora="lm")
        y += 190
    text(d, (2560, y), "5 + 5 = 10", 96, MOV, bold=True, ancora="lm")
    text(d, (2560, y + 110), "5 e perechea lui însuși", 52, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def cercul_care_creste():
    img, d = pagina(A4_LAT)
    text(d, (1754, 180), "Cercul care crește", 120, MOV, bold=True)
    text(d, (1754, 310), "Pe aceeași rază stau numerele care se termină cu aceeași cifră", 60, GRI)
    c = (1300, 1400)
    raze = (300, 500, 700, 900)
    for k in range(10):
        col = TURCOAZ if k in (3, 7) else GRI_DESCHIS
        linie(d, c, punct_pe_cerc(c, 1000, k), col, 12 if k in (3, 7) else 6)
    for rr in raze:
        cerc(d, c, rr, GRI_DESCHIS, grosime=4)
    cerc(d, c, 18, MOV, MOV)
    for n in range(1, 41):
        rr = raze[(n - 1) // 10]
        p = punct_pe_cerc(c, rr, n)
        if n % 10 == 7:
            cerc(d, p, 62, TURCOAZ, TURCOAZ, 4)
            text(d, p, str(n), 60, ALB, bold=True)
        elif n % 10 == 3:
            cerc(d, p, 62, TURCOAZ, ALB, 6)
            text(d, p, str(n), 60, TURCOAZ, bold=True)
        elif n % 10 == 0:
            cerc(d, p, 62, MOV, MOV, 4)
            text(d, p, str(n), 60, ALB, bold=True)
        else:
            cerc(d, p, 62, ALB, ALB, 1)
            text(d, p, str(n), 60, MOV, bold=True)
    x = 2450
    randuri = [
        ("37 stă pe raza lui 7.", TURCOAZ, 84, True),
        ("Perechea lui 7 e 3.", TURCOAZ, 84, True),
        ("37 + 3 = 40", MOV, 110, True),
        ("", MOV, 40, False),
        ("Zecile rotunde stau", MOV, 64, False),
        ("toate sus: 10, 20, 30, 40.", MOV, 64, False),
        ("", MOV, 40, False),
        ("Perechea lui 17 până la 20?", GRI, 64, False),
        ("Perechea lui 27 până la 30?", GRI, 64, False),
    ]
    y = 720
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.55)
    subsol(d, 3508, 2480)
    return img


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pe abac: 37 + 3 = 40", 120, MOV, bold=True)
    abac(d, 520, 420, (3, 7), "37")
    abac(d, 2230, 420, (4, 0), "40", goala=1)
    linie(d, (1420, 1020), (2080, 1020), ROZ, 18)
    d.polygon([(2080 * S, 960 * S), (2170 * S, 1020 * S), (2080 * S, 1080 * S)], fill=ROZ)
    text(d, (1760, 920), "+ 3", 110, ROZ, bold=True)
    text(d, (1760, 1150), "scot 7, pun o zece", 52, ROZ)
    text(d, (1754, 2180), "Tija unităților s-a golit: 3 e perechea lui 7.", 72, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 200), "Cercul meu de zece", 110, MOV, bold=True)
    text(d, (160, 360), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 500), "1. Scrie în jurul cercului numerele de la 1 la 9, după 10.", 56, MOV, ancora="lm")
    text(d, (160, 590), "2. Unește cu aceeași culoare perechile care fac 10.", 56, MOV, ancora="lm")
    for cy in (1310, 2720):
        c, r = (1240, cy), 460
        cerc(d, c, r, GRI_DESCHIS, grosime=6)
        for k in range(10):
            cerc(d, punct_pe_cerc(c, r, k), 30, MOV, MOV, 2)
        text(d, punct_pe_cerc(c, r + 100, 10), "10", 72, MOV, bold=True)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "1.01 - "
    salveaza([cercul_celor_zece()], IESIRE / (n + "1 Cercul celor zece puncte"))
    salveaza([cercul_care_creste()], IESIRE / (n + "2 Cercul care creste"))
    salveaza([pe_abac()], IESIRE / (n + "3 Pe abac, 37 plus 3"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, cercul meu de zece"))
    usor = [k for k in range(1, 10) for _ in range(8 if k == 5 else 4)]
    greu = [37, 63, 48, 52, 21, 79, 56, 44, 15, 85, 34, 66, 72, 28, 19, 81, 26, 74, 43, 57]
    salveaza(cartonase(usor, 300, MOV) + cartonase(greu, 240, ROZ), IESIRE / (n + "5 Cartonase pentru jocul Perechi de 10"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
