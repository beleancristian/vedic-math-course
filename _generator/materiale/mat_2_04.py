"""Materialele de printat pentru ghidul 2.04 - Dublez și adaug vecinul (înmulțirea cu 12-19).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_04.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.04 - Dublez si adaug vecinul/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.04 - Dublez si adaug vecinul" / "Materiale"
PASI = [("1. Prima cifră", TURCOAZ), ("2. Dublez și adaug vecinul", ROZ), ("3. Ultima, dublată", PORTOCALIU)]


def bucati(a, m):
    """Bucățile lui a × m (m între 12 și 19) și numărul din minte după fiecare bucată."""
    d, c = m - 10, [int(x) for x in str(a)]
    buc = [c[0]] + [c[i] * d + c[i + 1] for i in range(len(c) - 1)] + [c[-1] * d]
    minte, t = [], 0
    for b in buc:
        t = t * 10 + b
        minte.append(t)
    assert t == a * m, (a, m)
    return buc, minte


def sageata(d, a, b, culoare, grosime=14, varf=50):
    """Săgeată orizontală de la a la b (b la dreapta lui a)."""
    linie(d, a, (b[0] - varf, b[1]), culoare, grosime)
    d.polygon([((b[0] - varf) * S, (b[1] - varf * 0.7) * S), (b[0] * S, b[1] * S),
               ((b[0] - varf) * S, (b[1] + varf * 0.7) * S)], fill=culoare)


def numarul(d, cx, y, cifre, pas, col, d_ori):
    """Numărul cu cifrele lui; la pasul 1 prima cifră, la pasul 2 cifra dublată și vecinul, la pasul 3 ultima."""
    dx = 150
    xs = [cx - dx / 2 * (len(cifre) - 1) + i * dx for i in range(len(cifre))]
    marcate = {0: {0: None}, 1: {0: f"× {d_ori}", 1: "+"}, 2: {len(cifre) - 1: f"× {d_ori}"}}[pas]
    for i, cf in enumerate(cifre):
        text(d, (xs[i], y), cf, 170, col if i in marcate else GRI, bold=True)
        if marcate.get(i):
            text(d, (xs[i], y - 150), marcate[i], 58, col, bold=True)
        if i in marcate:
            linie(d, (xs[i] - 55, y + 110), (xs[i] + 55, y + 110), col, 12)


def cadru(d, cx, pas, cifre, d_ori, randuri, jos, eticheta_jos=None):
    titlu, col = PASI[pas]
    dreptunghi(d, (cx - 480, 470), (cx + 480, 2060), col, None, 8, 40)
    text(d, (cx, 570), titlu, 64, col, bold=True)
    numarul(d, cx, 900, cifre, pas, col, d_ori)
    y = 1260
    for t, px in randuri:
        text(d, (cx, y), t, px, MOV, bold=True)
        y += int(px * 1.5)
    if eticheta_jos:
        text(d, (cx, 1740), eticheta_jos, 54, GRI)
    text(d, (cx, 1890), jos, 150 if len(jos) < 4 else 120, col, bold=True)


def pe_pasi_23_12():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Dublez și adaug vecinul: 23 × 12", 112, MOV, bold=True)
    text(d, (1754, 300), "La 12 dublez. Vecinul e cifra din dreapta.", 62, GRI)
    for k, (cx, randuri, jos) in enumerate([
        (640, [("prima cifră coboară", 60)], "2"),
        (1754, [("2 × 2 + 3 = 7", 84)], "7"),
        (2868, [("3 × 2 = 6", 84), ("n-are vecin", 56)], "6"),
    ]):
        cadru(d, cx, k, "23", 2, randuri, jos, "bucata")
    text(d, (1754, 2230), "Bucățile 2, 7 și 6 se lipesc: 23 × 12 = 276", 84, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def numarul_creste_34_12():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "34 × 12: numărul din minte crește", 112, MOV, bold=True)
    text(d, (1754, 300), "La fiecare bucată: ce am, ori 10, plus bucata nouă", 62, GRI)
    for k, (cx, randuri, minte) in enumerate([
        (640, [("bucata 3", 72)], "3"),
        (1754, [("3 × 2 + 4 = 10", 72), ("3 × 10 + 10 = 40", 68)], "40"),
        (2868, [("4 × 2 = 8", 72), ("40 × 10 + 8 = 408", 68)], "408"),
    ]):
        cadru(d, cx, k, "34", 2, randuri, minte, "în minte:")
    for x in (1135, 2249):
        sageata(d, (x, 1890), (x + 124, 1890), MOV, 12, 40)
    text(d, (1754, 2200), "34 × 12 = 408", 104, MOV, bold=True)
    text(d, (1754, 2330), "Proba pe drumul lung: 340 + 68 = 408", 56, GRI)
    subsol(d, 3508, 2480)
    return img


def de_la_12_la_19():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "De la 12 la 19: se schimbă doar „ori cât”", 104, MOV, bold=True)
    text(d, (1754, 300), "Cifra a doua a înmulțitorului spune de câte ori iei fiecare cifră", 58, GRI)
    # stânga: tabelul înmulțitorilor
    dreptunghi(d, (180, 450), (1180, 2150), MOV, None, 8, 40)
    for i, m in enumerate(range(12, 20)):
        y = 600 + i * 200
        text(d, (430, y), f"× {m}", 96, MOV, bold=True)
        sageata(d, (620, y), (760, y), GRI, 10, 34)
        text(d, (960, y), f"ori {m - 10}", 84, ROZ if m == 13 else MOV, bold=True)
    # dreapta: 47 × 13, bucățile și numărul din minte
    x0 = 1380
    text(d, (2380, 560), "47 × 13: fiecare cifră ori 3", 84, ROZ, bold=True)
    randuri = [
        ("prima cifră", "4", "4", TURCOAZ),
        ("4 × 3 + 7", "19", "4 × 10 + 19 = 59", ROZ),
        ("7 × 3", "21", "59 × 10 + 21 = 611", PORTOCALIU),
    ]
    text(d, (x0 + 380, 760), "bucata", 50, GRI)
    text(d, (x0 + 1480, 760), "în minte", 50, GRI)
    for i, (calc, buc, minte, col) in enumerate(randuri):
        y = 960 + i * 330
        dreptunghi(d, (x0, y - 120), (x0 + 1950, y + 120), col, None, 8, 30)
        text(d, (x0 + 60, y), calc, 76, col, bold=True, ancora="lm")
        text(d, (x0 + 760, y), buc, 96, col, bold=True)
        sageata(d, (x0 + 880, y), (x0 + 1010, y), GRI, 10, 34)
        text(d, (x0 + 1480, y), minte, 72, MOV, bold=True)
    text(d, (2380, 1960), "47 × 13 = 611", 110, MOV, bold=True)
    text(d, (2380, 2100), "Proba pe drumul lung: 470 + 141 = 611", 56, GRI)
    subsol(d, 3508, 2480)
    return img


FISA = [(23, 12, True), (31, 12, False), (42, 12, False), (64, 12, False), (57, 12, False), (26, 13, False),
        (38, 15, False)]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Dublez și adaug vecinul", 104, MOV, bold=True)
    text(d, (160, 340), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 450), "Sus scrii bucățile, jos numărul din minte după fiecare bucată.", 48, MOV, ancora="lm")
    text(d, (160, 530), "Bucata: cifra ori cât spune înmulțitorul, plus vecinul din dreapta.", 48, MOV, ancora="lm")
    text(d, (160, 610), "În minte: ce am, ori 10, plus bucata nouă.", 48, MOV, ancora="lm")
    y0, pas_y = 760, 385
    xs = (880, 1370, 1860)
    for r, (a, m, model) in enumerate(FISA):
        y = y0 + r * pas_y
        buc, minte = bucati(a, m)
        if r == 0:
            text(d, (160, y - 50), "Model:", 44, GRI, bold=True, ancora="lm")
        if r == 1:
            linie(d, (160, y - 55), (2320, y - 55), GRI_DESCHIS, 4)
        text(d, (160, y + 140), f"{a} × {m}", 96, MOV, bold=True, ancora="lm")
        text(d, (xs[0] - 40, y + 55), "bucăți", 36, GRI, ancora="rm")
        text(d, (xs[0] - 40, y + 225), "în minte", 36, GRI, ancora="rm")
        for k, x in enumerate(xs):
            contur = GRI if model else MOV
            dreptunghi(d, (x, y), (x + 400, y + 110), contur, None, 5, 20)
            dreptunghi(d, (x, y + 150), (x + 400, y + 300), contur, None, 6, 24)
            if model:
                text(d, (x + 200, y + 55), str(buc[k]), 72, GRI, bold=True)
                text(d, (x + 200, y + 225), str(minte[k]), 88, GRI, bold=True)
            if k < 2:
                sageata(d, (x + 410, y + 225), (x + 480, y + 225), GRI, 7, 26)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "2.04 - "
    salveaza([pe_pasi_23_12()], IESIRE / (n + "1 Dublez si adaug vecinul, 23 ori 12"))
    salveaza([numarul_creste_34_12()], IESIRE / (n + "2 Numarul din minte creste, 34 ori 12"))
    salveaza([de_la_12_la_19()], IESIRE / (n + "3 De la 12 la 19, 47 ori 13"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, bucati si numarul din minte"))
    for a, m, _ in FISA:
        print(a, "×", m, *bucati(a, m))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
