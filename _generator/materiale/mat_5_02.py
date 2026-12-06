"""Materialele de printat pentru ghidul 5.02 - Fracții în cruce.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_5_02.py``.
Scrie în `Ghiduri de predare/Treapta 5/5.02 - Fractii - adunare prin vertical si incrucisat,
comparare, simplificare/Materiale/`.

Fracțiile se desenează mereu cu linie de fracție, una peste alta; la numerele cu întregi,
fracția e scrisă mic, lângă întregi (decizia lui Cristian).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   cerc, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 5"
          / "5.02 - Fractii in cruce" / "Materiale")

# Cartonașele jocului „Scara fracțiilor”: 20 de fracții, toate diferite ca mărime, numitori 3..12.
CARTONASE = [(2, 3), (5, 8), (7, 11), (4, 9), (3, 7), (5, 9), (4, 7), (3, 5), (5, 12), (2, 5),
             (7, 12), (3, 4), (5, 7), (7, 10), (8, 11), (1, 3), (3, 8), (5, 6), (6, 11), (4, 5)]


# ---------------------------------------------------------------- unelte pentru fracții

def lat(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def lat_fractie(sus, jos, px):
    return max(lat(sus, px), lat(jos, px)) + px * 0.35


def fractie(d, x, y, sus, jos, px, col=MOV, col_jos=None):
    """Fracție pe două rânduri, centrată pe x, cu linia de fracție la înălțimea y."""
    w = lat_fractie(sus, jos, px)
    text(d, (x, y - px * 0.64), sus, px, col, bold=True)
    linie(d, (x - w / 2, y), (x + w / 2, y), col, max(5, px * 0.075))
    text(d, (x, y + px * 0.66), jos, px, col_jos or col, bold=True)
    return w


def lat_mixt(intreg, sus, jos, px):
    return lat(intreg, px) + px * 0.12 + lat_fractie(sus, jos, px * 0.55)


def mixt(d, x, y, intreg, sus, jos, px, col=MOV):
    """Număr cu întregi, centrat pe x: întregul mare, fracția mică lângă el, una peste alta."""
    w = lat_mixt(intreg, sus, jos, px)
    x0 = x - w / 2
    wi = lat(intreg, px)
    text(d, (x0 + wi / 2, y), intreg, px, col, bold=True)
    wf = lat_fractie(sus, jos, px * 0.55)
    fractie(d, x0 + wi + px * 0.12 + wf / 2, y - px * 0.02, sus, jos, px * 0.55, col)
    return w


def rand(d, x, y, bucati, px, col=MOV, ancora="centru"):
    """Un rând de calcul: bucățile sunt texte ("+", "=") sau fracții ("f", sus, jos) sau numere cu întregi
    ("m", întreg, sus, jos). O bucată poate avea la final culoarea ei. Întoarce lățimea."""
    spatiu = px * 0.32

    def latime(b):
        if isinstance(b, str):
            return lat(b, px)
        if b[0] == "f":
            return lat_fractie(b[1], b[2], px)
        if b[0] == "m":
            return lat_mixt(b[1], b[2], b[3], px * 1.25)
        return lat(b[1], px)

    total = sum(latime(b) for b in bucati) + spatiu * (len(bucati) - 1)
    xc = x - total / 2 if ancora == "centru" else x
    for b in bucati:
        w = latime(b)
        mij = xc + w / 2
        if isinstance(b, str):
            text(d, (mij, y), b, px, col, bold=True)
        elif b[0] == "f":
            fractie(d, mij, y, b[1], b[2], px, b[3] if len(b) > 3 else col)
        elif b[0] == "m":
            mixt(d, mij, y, b[1], b[2], b[3], px * 1.25, b[4] if len(b) > 4 else col)
        else:  # ("t", text, culoare)
            text(d, (mij, y), b[1], px, b[2] if len(b) > 2 else col, bold=True)
        xc += w + spatiu
    return total


def sageata(d, a, b, col, gros=12, varf=44):
    """Săgeată dreaptă de la a la b, în orice direcție."""
    import math
    ux, uy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    baza = (b[0] - ux * varf, b[1] - uy * varf)
    linie(d, a, baza, col, gros)
    px_, py_ = -uy, ux
    pts = [(baza[0] + px_ * varf * 0.7, baza[1] + py_ * varf * 0.7), b,
           (baza[0] - px_ * varf * 0.7, baza[1] - py_ * varf * 0.7)]
    d.polygon([(p[0] * S, p[1] * S) for p in pts], fill=col)


def ciocolata(d, x0, y0, randuri, coloane, latura, culori, numere=None):
    """O ciocolată cu pătrățele. culori: dicționar (rând, coloană) -> culoare; numere: (rând, coloană) -> text."""
    for r in range(randuri):
        for c in range(coloane):
            a = (x0 + c * latura, y0 + r * latura)
            b = (a[0] + latura, a[1] + latura)
            col = culori.get((r, c))
            d.rectangle([a[0] * S, a[1] * S, b[0] * S, b[1] * S], fill=col or ALB, outline=MOV, width=5 * S)
            if numere and (r, c) in numere:
                text(d, (a[0] + latura / 2, a[1] + latura / 2), numere[(r, c)], latura * 0.36,
                     ALB if col else MOV, bold=True)
    dreptunghi(d, (x0, y0), (x0 + coloane * latura, y0 + randuri * latura), MOV, None, 12, 6)


# ---------------------------------------------------------------- 1. ciocolata

def ciocolata_15():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "O ciocolată cu 15 pătrățele", 112, MOV, bold=True)
    text(d, (1754, 270), "3 rânduri de câte 5 pătrățele. Fiecare pătrățel e o cincisprezecime.", 58, GRI)
    L = 140
    # 2/3 = două rânduri din trei
    xa, xb, y = 520, 2100, 380
    roz = {(r, c): ROZ for r in range(2) for c in range(5)}
    ciocolata(d, xa, y, 3, 5, L, roz, {(r, c): str(r * 5 + c + 1) for r in range(2) for c in range(5)})
    tur = {(r, c): TURCOAZ for r in range(3) for c in range(4)}
    ciocolata(d, xb, y, 3, 5, L, tur, {(r, c): str(c * 3 + r + 1) for r in range(3) for c in range(4)})
    text(d, (1754, y + 1.5 * L), "+", 140, MOV, bold=True)
    for xc, bucati, nota, col in [
        (xa + 2.5 * L, [("f", "2", "3", ROZ), "=", ("f", "10", "15", ROZ)], "2 rânduri de câte 5: 2 × 5 = 10", ROZ),
        (xb + 2.5 * L, [("f", "4", "5", TURCOAZ), "=", ("f", "12", "15", TURCOAZ)], "4 coloane de câte 3: 4 × 3 = 12", TURCOAZ),
    ]:
        rand(d, xc, 960, bucati, 76)
        text(d, (xc, 1130), nota, 50, col, bold=True)
    # împreună: 22 de pătrățele, o ciocolată întreagă și încă 7
    y2 = 1300
    culori1 = {(r, c): (ROZ if r < 2 else TURCOAZ) for r in range(3) for c in range(5)}
    ciocolata(d, 330, y2, 3, 5, L, culori1, {(r, c): str(r * 5 + c + 1) for r in range(3) for c in range(5)})
    culori2 = {(k // 5, k % 5): TURCOAZ for k in range(7)}
    ciocolata(d, 330 + 5 * L + 90, y2, 3, 5, L, culori2, {(k // 5, k % 5): str(16 + k) for k in range(7)})
    rand(d, 2560, y2 + 1.5 * L, [("f", "22", "15"), "=", ("m", "1", "7", "15")], 110)
    text(d, (2560, y2 + 3 * L + 20), "o ciocolată întreagă și încă 7 pătrățele", 46, GRI)
    text(d, (1754, 2030), "10 + 12 = 22 de pătrățele, din ciocolate de câte 15.", 66, MOV, bold=True)
    text(d, (1754, 2170), "15 = 3 × 5: rândurile ori coloanele.", 58, PORTOCALIU, bold=True)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 2. pas cu pas

def perechea(d, cx, y, px=170, col_sus=(MOV, MOV), col_jos=(MOV, MOV)):
    """2/3 și 4/5, una lângă alta, fără semn între ele (acolo trec liniile)."""
    xs = (cx - 230, cx + 230)
    for x, (s, j), cs, cj in zip(xs, (("2", "3"), ("4", "5")), col_sus, col_jos):
        fractie(d, x, y, s, j, px, cs, cj)
    return xs


def pas_cu_pas():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Fracții în cruce, pas cu pas", 112, MOV, bold=True)
    text(d, (1754, 270), "Aceeași cruce ca la Vertical și încrucișat", 58, GRI)
    y = 900
    capete = [("1. Jos: numitorii", PORTOCALIU), ("2. Sus: în cruce", MOV), ("3. Rezultatul", MOV)]
    for k, cx in enumerate((640, 1754, 2868)):
        titlu, col = capete[k]
        dreptunghi(d, (cx - 500, 360), (cx + 500, 1640), GRI_DESCHIS, None, 8, 40)
        text(d, (cx, 460), titlu, 66, col, bold=True)
        if k == 0:
            xs = perechea(d, cx, y, col_sus=(GRI, GRI), col_jos=(PORTOCALIU, PORTOCALIU))
            text(d, (cx, y), "+", 110, GRI, bold=True)
            yb = y + 250
            linie(d, (xs[0], y + 185), (xs[0], yb), PORTOCALIU, 14)
            linie(d, (xs[1], y + 185), (xs[1], yb), PORTOCALIU, 14)
            linie(d, (xs[0] - 7, yb), (xs[1] + 7, yb), PORTOCALIU, 14)
            text(d, (cx, 1330), "3 × 5 = 15", 84, PORTOCALIU, bold=True)
            text(d, (cx, 1460), "numitorul rezultatului", 46, GRI)
        elif k == 1:
            xs = perechea(d, cx, y, col_sus=(ROZ, TURCOAZ), col_jos=(TURCOAZ, ROZ))
            linie(d, (xs[0] + 70, y - 90), (xs[1] - 70, y + 90), ROZ, 14)
            linie(d, (xs[0] + 70, y + 90), (xs[1] - 70, y - 90), TURCOAZ, 14)
            rand(d, cx, 1310, [("t", "2 × 5", ROZ), "+", ("t", "3 × 4", TURCOAZ)], 76)
            rand(d, cx, 1450, [("t", "10", ROZ), "+", ("t", "12", TURCOAZ), "=", "22"], 76)
        else:
            fractie(d, cx, y, "22", "15", 170, MOV, PORTOCALIU)
            rand(d, cx, 1340, [("t", "adică", GRI), ("m", "1", "7", "15")], 90)
            text(d, (cx, 1500), "1 întreg și 7 cincisprezecimi", 44, GRI)
    dreptunghi(d, (300, 1760), (3208, 2300), ROZ, None, 8, 40)
    text(d, (1754, 1850), "La scădere, la fel, cu minus. Pornești mereu din stânga sus:", 60, ROZ, bold=True)
    rand(d, 1754, 2110, [("f", "5", "6"), "−", ("f", "2", "7"), "=", ("f", "5 × 7 − 6 × 2", "6 × 7"),
                         "=", ("f", "35 − 12", "42"), "=", ("f", "23", "42")], 78)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 3. care e mai mare

def care_e_mai_mare():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Care e mai mare?", 112, MOV, bold=True)
    text(d, (1754, 270), "Doar crucea, fără numitor", 58, GRI)
    y, px = 1260, 230
    xs = (1150, 2360)
    fractie(d, xs[0], y, "3", "7", px, MOV)
    fractie(d, xs[1], y, "4", "9", px, MOV)
    ys, yj = y - px * 0.64, y + px * 0.66
    linie(d, (xs[0] + 90, ys + 40), (xs[1] - 90, yj - 40), ROZ, 16)
    linie(d, (xs[1] - 90, ys + 40), (xs[0] + 90, yj - 40), TURCOAZ, 16)
    for x, rez, calc, col in ((xs[0], "27", "3 × 9", ROZ), (xs[1], "28", "4 × 7", TURCOAZ)):
        dreptunghi(d, (x - 230, 450), (x + 230, 820), col, None, 12, 40)
        text(d, (x, 590), rez, 170, col, bold=True)
        text(d, (x, 760), calc, 54, col, bold=True)
    rand(d, 1754, 1760, ["28 e mai mare decât 27, deci", ("f", "4", "9"), "e mai mare."], 76)
    dreptunghi(d, (400, 1990), (3108, 2310), GRI_DESCHIS, None, 8, 40)
    text(d, (1754, 2090), "Fiecare fracție primește deasupra produsul care pornește din numărătorul ei.", 56, MOV, bold=True)
    text(d, (1754, 2210), "Produsul mai mare arată fracția mai mare.", 56, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 4. simplificarea

def simplificarea():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Simplificarea în trepte", 112, MOV, bold=True)
    text(d, (1754, 270), "Scoți ce au comun sus și jos. Păstrezi ce rămâne.", 58, GRI)
    trepte = [("36", "48", 430, 620), ("18", "24", 1130, 930), ("9", "12", 1830, 1240), ("3", "4", 2530, 1550)]
    for k, (s, j, x, y) in enumerate(trepte):
        col = ROZ if k == 3 else MOV
        fractie(d, x, y, s, j, 150, col)
        if k < 3:
            x2, y2 = trepte[k + 1][2], trepte[k + 1][3]
            sageata(d, (x + 170, y + 20), (x2 - 170, y2 - 40), GRI, 12, 44)
            text(d, ((x + x2) / 2 + 40, (y + y2) / 2 - 110), ["÷ 2", "÷ 2", "÷ 3"][k], 76, TURCOAZ, bold=True)
    dreptunghi(d, (2290, 400), (3390, 1110), GRI_DESCHIS, None, 8, 40)
    text(d, (2840, 480), "Cum vezi repede", 56, MOV, bold=True)
    for i, t in enumerate(["La 2: ultima cifră e pară.", "La 3: suma cifrelor se împarte la 3.",
                           "La 5: ultima cifră e 0 sau 5.", "La 9: suma cifrelor se împarte la 9."]):
        text(d, (2350, 600 + i * 125), t, 44, MOV, ancora="lm")
    rand(d, 1754, 1990, ["Dintr-odată:", ("f", "36", "48"), "=", ("f", "3", "4"),
                         ("t", "sus și jos împărțite la 12", GRI)], 70)
    text(d, (1754, 2250), "Te oprești când sus și jos nu se mai împart la același număr.", 62, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 5. numere cu întregi

def placinta(d, c, r, parti, pline, col):
    """Un cerc împărțit în `parti` felii, cu `pline` felii colorate."""
    x, y = c
    box = [(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S]
    for k in range(parti):
        a0, a1 = -90 + 360 * k / parti, -90 + 360 * (k + 1) / parti
        d.pieslice(box, a0, a1, fill=col if k < pline else ALB, outline=MOV, width=6 * S)


def numere_cu_intregi():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Numere cu întregi", 112, MOV, bold=True)
    text(d, (1754, 270), "Fracția se scrie mic, lângă întregi, una peste alta.", 58, GRI)
    mixt(d, 560, 640, "2", "3", "4", 300, MOV)
    for i, pline in enumerate((4, 4, 3)):
        placinta(d, (1180 + i * 360, 640), 150, 4, pline, TURCOAZ if i < 2 else ROZ)
    text(d, (2420, 580), "Se citește:", 50, GRI, ancora="lm")
    text(d, (2420, 700), "2 întregi și 3 pătrimi", 70, MOV, bold=True, ancora="lm")
    linie(d, (300, 900), (3208, 900), GRI_DESCHIS, 6)
    rand(d, 1754, 1060, [("m", "2", "3", "4"), "+", ("m", "1", "2", "3")], 110)
    x0 = 420
    text(d, (x0, 1300), "Întregii:", 60, GRI, bold=True, ancora="lm")
    rand(d, 1150, 1300, ["2 + 1 = 3"], 76, ancora="stanga")
    text(d, (x0, 1580), "Fracțiile, în cruce:", 60, GRI, bold=True, ancora="lm")
    rand(d, 1150, 1580, [("f", "3", "4"), "+", ("f", "2", "3"), "=", ("f", "3 × 3 + 4 × 2", "12"), "=",
                         ("f", "17", "12"), "=", ("m", "1", "5", "12")], 72, ancora="stanga")
    text(d, (x0, 1880), "Împreună:", 60, GRI, bold=True, ancora="lm")
    rand(d, 1150, 1880, ["3 +", ("m", "1", "5", "12"), "=", ("m", "4", "5", "12", ROZ)], 76, ancora="stanga")
    dreptunghi(d, (400, 2070), (3108, 2310), ROZ, None, 8, 40)
    text(d, (1754, 2190), "Fracția de lângă întregi trebuie să fie mai mică decât 1.", 60, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 6. fișa copilului

def gol(d, x, y, px, lat_casuta=None):
    """O fracție de completat: două căsuțe, cu linia de fracție între ele."""
    w = lat_casuta or px * 2.1
    h = px * 1.05
    dreptunghi(d, (x - w / 2, y - h - 18), (x + w / 2, y - 18), GRI, None, 4, 14)
    linie(d, (x - w / 2 - 10, y), (x + w / 2 + 10, y), MOV, max(5, px * 0.075))
    dreptunghi(d, (x - w / 2, y + 18), (x + w / 2, y + h + 18), GRI, None, 4, 14)
    return w + 20


def gol_mixt(d, x, y, px):
    """Un număr cu întregi de completat: o căsuță mare pentru întregi, două mici pentru fracție."""
    dreptunghi(d, (x - 190, y - px * 0.7), (x - 30, y + px * 0.7), GRI, None, 4, 14)
    gol(d, x + 100, y, px * 0.62, 150)


def exercitiu(d, x, y, a, op, b, px=96, mixte=False):
    """a op b = [ ], cu fracțiile una peste alta. a, b: (sus, jos) sau (întreg, sus, jos)."""
    if mixte:
        bucati = [("m", *a), op, ("m", *b), "="]
    else:
        bucati = [("f", *a), op, ("f", *b), "="]
    w = rand(d, x, y, bucati, px, ancora="stanga")
    if mixte:
        gol_mixt(d, x + w + 230, y, px)
    else:
        gol(d, x + w + 40 + px * 1.05, y, px * 0.9)


def fisa_copilului():
    pag = []
    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Fracții în cruce", 104, MOV, bold=True)
    text(d, (160, 310), "Numele: ______________________", 56, MOV, ancora="lm")
    text(d, (160, 430), "A. Colorează jumătate din prima ciocolată și o treime din a doua.", 48, MOV, bold=True, ancora="lm")
    for x0 in (380, 1330):
        ciocolata(d, x0, 500, 2, 3, 150, {})
    text(d, (160, 960), "În total am colorat ____ pătrățele din 6, adică", 48, MOV, ancora="lm")
    gol(d, 1410, 965, 70, 150)
    text(d, (160, 1110), "B. Adună în cruce.", 48, MOV, bold=True, ancora="lm")
    for (x, y), (a, b) in zip([(170, 1330), (1290, 1330), (170, 1640), (1290, 1640)],
                              [(("1", "3"), ("2", "5")), (("3", "4"), ("1", "5")),
                               (("1", "2"), ("3", "7")), (("2", "5"), ("5", "6"))]):
        exercitiu(d, x, y, a, "+", b)
    text(d, (160, 1880), "C. Scade. Pornești din stânga sus.", 48, MOV, bold=True, ancora="lm")
    for x, (a, b) in zip((170, 1290), [(("3", "4"), ("2", "3")), (("5", "6"), ("3", "5"))]):
        exercitiu(d, x, 2110, a, "−", b)
    text(d, (160, 2360), "D. Care e mai mare? Scrie produsul din cruce deasupra fracției lui.", 48, MOV, bold=True, ancora="lm")
    text(d, (160, 2440), "Încercuiește fracția mai mare.", 48, MOV, bold=True, ancora="lm")
    for cx, (a, b) in zip((440, 1240, 2040), [(("2", "3"), ("5", "7")), (("5", "9"), ("4", "7")), (("3", "5"), ("5", "8"))]):
        for x, fr in ((cx - 190, a), (cx + 190, b)):
            dreptunghi(d, (x - 110, 2580), (x + 110, 2720), GRI, None, 4, 14)
            fractie(d, x, 2950, fr[0], fr[1], 110, MOV)
        text(d, (cx, 2950), "sau", 50, GRI)
    subsol(d, 2480, 3508)
    pag.append(img)

    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Fracții în cruce, a doua oră", 96, MOV, bold=True)
    text(d, (160, 310), "Numele: ______________________", 56, MOV, ancora="lm")
    text(d, (160, 450), "E. Simplifică până la capăt. Folosește câte trepte ai nevoie.", 48, MOV, bold=True, ancora="lm")
    for y, (s, j) in zip((690, 1010, 1330), [("30", "42"), ("28", "35"), ("48", "72")]):
        w = rand(d, 170, y, [("f", s, j)], 96, ancora="stanga")
        x = 170 + w
        for k in range(3):
            text(d, (x + 90, y), "=", 96, MOV, bold=True)
            gol(d, x + 330, y, 86, 190)
            x += 480
    text(d, (160, 1580), "F. Numitorii se împart la același număr. Adună sau scade.", 48, MOV, bold=True, ancora="lm")
    for x, (a, op, b) in zip((170, 1290), [(("5", "6"), "−", ("3", "8")), (("3", "10"), "+", ("4", "15"))]):
        exercitiu(d, x, 1820, a, op, b)
    text(d, (160, 2080), "G. Numere cu întregi. Întâi întregii, apoi fracțiile în cruce.", 48, MOV, bold=True, ancora="lm")
    for y, (a, op, b) in zip((2330, 2660, 2990), [(("1", "1", "2"), "+", ("2", "2", "5")),
                                                   (("5", "3", "4"), "−", ("2", "1", "3")),
                                                   (("3", "2", "3"), "+", ("1", "3", "4"))]):
        exercitiu(d, 170, y, a, op, b, 90, mixte=True)
    subsol(d, 2480, 3508)
    pag.append(img)
    return pag


# ---------------------------------------------------------------- 7. cartonașele

def cartonase_fractii(fractii):
    img, d = pagina(A4_PORT)
    lat_c, inalt, marg, spatiu = 530, 610, 120, 40
    for i, (k, dd) in enumerate(fractii):
        x = marg + (i % 4) * (lat_c + spatiu)
        y = 180 + (i // 4) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat_c, y + inalt), GRI, None, 4, 36)
        fractie(d, x + lat_c / 2, y + inalt / 2 + 10, str(k), str(dd), 170, MOV)
        text(d, (x + 50, y + 60), f"{k}/{dd}", 40, GRI, ancora="lm")
    text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
    return img


if __name__ == "__main__":
    n = "5.02 - "
    salveaza([ciocolata_15()], IESIRE / (n + "1 Ciocolata cu 15 patratele"))
    salveaza([pas_cu_pas()], IESIRE / (n + "2 Fractii in cruce, pas cu pas"))
    salveaza([care_e_mai_mare()], IESIRE / (n + "3 Care e mai mare, 3 supra 7 sau 4 supra 9"))
    salveaza([simplificarea()], IESIRE / (n + "4 Simplificarea in trepte"))
    salveaza([numere_cu_intregi()], IESIRE / (n + "5 Numere cu intregi"))
    salveaza(fisa_copilului(), IESIRE / (n + "6 Fisa copilului, fractii in cruce"))
    salveaza([cartonase_fractii(CARTONASE)], IESIRE / (n + "7 Cartonase pentru jocul Scara fractiilor"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
