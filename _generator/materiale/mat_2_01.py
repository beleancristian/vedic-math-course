"""Materialele de printat pentru ghidul 2.01 - Dublu, jumătate și zerouri (Înmulțirea cu 4, 8, 5, 25, 50).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_01.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.01 - Dublu, jumatate si zerouri/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   abac, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.01 - Dublu, jumatate si zerouri" / "Materiale"

# Mișcările pentru fiecare înmulțitor: ce se face la fiecare pas, pe rând.
MISCARI = {
    4: ["dublu", "dublu"],
    8: ["dublu", "dublu", "dublu"],
    5: ["pun un zero", "jumătate"],
    50: ["pun două zerouri", "jumătate"],
    25: ["pun două zerouri", "jumătate", "jumătate"],
}


def lant(a, m):
    """Numerele din lanț, pas cu pas: 82 × 25 → [8200, 4100, 2050]."""
    pasi, x = [], a
    for mis in MISCARI[m]:
        if mis == "dublu":
            x = x * 2
        elif mis == "pun un zero":
            x = x * 10
        elif mis == "pun două zerouri":
            x = x * 100
        else:
            assert x % 2 == 0, (a, m, x)
            x = x // 2
        pasi.append(x)
    assert pasi[-1] == a * m, (a, m)
    return pasi


def latime(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def sageata(d, x1, x2, y, col=GRI, grosime=10):
    linie(d, (x1, y), (x2 - 40, y), col, grosime)
    d.polygon([((x2 - 50) * S, (y - 30) * S), (x2 * S, y * S), ((x2 - 50) * S, (y + 30) * S)], fill=col)


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "46 × 5 = 230", 120, MOV, bold=True)
    text(d, (1754, 300), "Pun un zero, apoi iau jumătatea", 64, GRI)
    abac(d, 300, 420, (4, 6, 0), "46 × 10 = 460")
    abac(d, 2130, 420, (2, 3, 0), "46 × 5 = 230")
    sageata(d, 1440, 2080, 1020, ROZ, 18)
    text(d, (1760, 900), "jumătate", 96, ROZ, bold=True)
    text(d, (1760, 1140), "5 e jumătate din 10", 52, ROZ)
    text(d, (1754, 2220), "Zeroul îl pune abacul: 46 se mută cu o tijă la stânga.", 64, TURCOAZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def plansa():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Dublu, jumătate și zerouri", 120, MOV, bold=True)
    text(d, (1754, 300), "Cinci înmulțiri, două mișcări", 64, GRI)
    randuri = [(4, 35), (8, 26), (5, 47), (50, 27), (25, 82)]
    x_ori, x_ce, x_ex = 260, 700, 1700
    text(d, (x_ori, 450), "Ori", 52, GRI, ancora="lm")
    text(d, (x_ce, 450), "Ce faci", 52, GRI, ancora="lm")
    text(d, (x_ex, 450), "De exemplu", 52, GRI, ancora="lm")
    y = 650
    for m, a in randuri:
        col = TURCOAZ if m in (4, 8) else ROZ
        if m == 5:
            linie(d, (260, y - 190), (3250, y - 190), GRI_DESCHIS, 6)
        text(d, (x_ori, y), f"× {m}", 130, col, bold=True, ancora="lm")
        if m in (50, 25):  # textul lung pe două rânduri, ca să nu ajungă în exemplu
            text(d, (x_ce, y - 45), MISCARI[m][0] + ",", 64, MOV, ancora="lm")
            text(d, (x_ce, y + 45), ", ".join(MISCARI[m][1:]), 64, MOV, ancora="lm")
        else:
            text(d, (x_ce, y), ", ".join(MISCARI[m]), 64, MOV, ancora="lm")
        pasi = [str(a)] + [str(p) for p in lant(a, m)]
        x = x_ex
        for i, p in enumerate(pasi):
            ultim = i == len(pasi) - 1
            text(d, (x, y), p, 100, col if ultim else MOV, bold=True, ancora="lm")
            x += latime(p, 100)
            if not ultim:
                sageata(d, x + 30, x + 170, y, GRI, 8)
                x += 210
        y += 380
    subsol(d, 3508, 2480)
    return img


# Fișa copilului: primul rând e modelul, completat.
FISA = [(35, 4), (64, 5), (23, 8), (36, 50), (44, 25), (28, 4), (39, 5), (43, 50), (58, 25), (17, 8)]


def rand_fisa(d, y, a, m, model=False):
    col = MOV
    text(d, (160, y), f"{a} × {m}", 90, col, bold=True, ancora="lm")
    pasi = lant(a, m)
    lat, inalt, pas = 420, 150, 560
    x = 700
    for i, mis in enumerate(MISCARI[m]):
        ultim = i == len(pasi) - 1
        text(d, (x + lat / 2, y - inalt / 2 - 36), mis, 38, GRI)
        dreptunghi(d, (x, y - inalt / 2), (x + lat, y + inalt / 2), MOV if ultim else GRI, None, 10 if ultim else 4, 24)
        if model:
            text(d, (x + lat / 2, y), str(pasi[i]), 80, MOV, bold=True)
        if not ultim:
            sageata(d, x + lat + 20, x + pas - 20, y, GRI, 6)
        x += pas


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Dublu, jumătate și zerouri", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 440), "1. Spune cu voce tare ce faci, apoi scrie fiecare număr în căsuța lui.", 46, MOV, ancora="lm")
    text(d, (160, 510), "2. Căsuța cu marginea groasă e rezultatul.", 46, MOV, ancora="lm")
    text(d, (160, 580), "3. Cam cât trebuie să iasă? Verifică înainte să treci mai departe.", 46, MOV, ancora="lm")
    y = 800
    for i, (a, m) in enumerate(FISA):
        if i == 0:
            text(d, (160, y - 130), "Model:", 44, MOV, bold=True, ancora="lm")
        rand_fisa(d, y, a, m, model=(i == 0))
        if i == 0:
            linie(d, (160, y + 130), (2320, y + 130), GRI_DESCHIS, 5)
        y += 270
    subsol(d, 2480, 3508)
    return img


PRETURI = [43, 68, 17, 36, 72, 29, 54, 85, 48, 63, 91, 24]


def cartonase_preturi():
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 700, 760, 140, 40
    for i, p in enumerate(PRETURI):
        x = marg + (i % 3) * (lat + spatiu)
        y = 150 + (i // 3) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + lat / 2, y + inalt / 2 - 70), str(p), 260, MOV, bold=True)
        text(d, (x + lat / 2, y + inalt / 2 + 160), "lei", 110, MOV, bold=True)
    text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
    return img


if __name__ == "__main__":
    for a, m in FISA:
        print(f"{a} × {m}:", " → ".join(str(p) for p in lant(a, m)))
    for p in PRETURI:
        print(f"{p} lei: ×5 {p * 5}; ×50 {p * 50}; ×25 {p * 25}")
    for a in (37, 26, 45, 19, 64, 38, 55, 73, 48, 29):
        print(f"lanț {a}: ×4 {lant(a, 4)}; ×8 {lant(a, 8)}")
    n = "2.01 - "
    salveaza([pe_abac()], IESIRE / (n + "1 Pe abac, 46 ori 10 si 46 ori 5"))
    salveaza([plansa()], IESIRE / (n + "2 Plansa, dublu, jumatate si zerouri"))
    salveaza([fisa_copilului()], IESIRE / (n + "3 Fisa copilului, dublu, jumatate si zerouri"))
    salveaza([cartonase_preturi()], IESIRE / (n + "4 Cartonase cu preturi"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
