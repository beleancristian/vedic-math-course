"""Materialele de printat pentru ghidul 4.09 - Rădăcina care iese exact.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_09.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.09 - Radacina care iese exact/Materiale/`.
"""
import math
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   cartonase, cerc, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.09 - Radacina care iese exact" / "Materiale")

# Culoarea fiecărei perechi de ultime cifre (1 și 9, 2 și 8, 3 și 7, 4 și 6; 5 singur).
PERECHE = {1: ROZ, 9: ROZ, 2: PORTOCALIU, 8: PORTOCALIU, 3: TURCOAZ, 7: TURCOAZ, 4: VERDE, 6: VERDE, 5: MOV, 0: MOV}

# Fișa copilului: șapte pătrate perfecte (unul de 3 cifre, unul cu egalitate la comparație: 1296) și un intrus.
FISA = [529, 1369, 3969, 2916, 7056, 1296, 6561, 2738]

# Jocul „Ștafeta rădăcinii”: 20 de pătrate perfecte de 3 și 4 cifre, altele decât cele din ghid și de pe fișă,
# apoi patru intruși (trei prinși de testul „Poate fi pătrat?”, unul prins doar la verificare: 7381).
JOC_RADACINI = [13, 16, 17, 22, 24, 29, 31, 34, 42, 44, 45, 53, 58, 62, 64, 71, 78, 82, 88, 99]
INTRUSI = [5321, 3427, 2888, 7381]


def latime(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def rand_colorat(d, x_centru, y, bucati, px, bold=True):
    """Un rând de text din bucăți colorate diferit, centrat pe x_centru. bucati: [(text, culoare), ...]."""
    total = sum(latime(t, px, bold) for t, _ in bucati)
    x = x_centru - total / 2
    pozitii = []
    for t, col in bucati:
        w = latime(t, px, bold)
        text(d, (x, y), t, px, col, bold=bold, ancora="lm")
        pozitii.append((x, x + w))
        x += w
    return pozitii


def sageata(d, a, b, col, grosime=12, varf=46):
    linie(d, a, b, col, grosime)
    ux, uy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    p1 = (b[0] + ux * varf, b[1] + uy * varf)
    p2 = (b[0] - uy * varf * 0.6, b[1] + ux * varf * 0.6)
    p3 = (b[0] + uy * varf * 0.6, b[1] - ux * varf * 0.6)
    d.polygon([(p[0] * S, p[1] * S) for p in (p1, p2, p3)], fill=col)


def pas_cu_pas():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "√5329 pas cu pas", 116, MOV, bold=True)
    text(d, (1754, 275), "Ce număr, înmulțit cu el însuși, dă 5329?", 60, GRI)
    rand_colorat(d, 1754, 470, [("53", TURCOAZ), ("2", GRI), ("9", ROZ)], 220)
    panouri = [
        (140, TURCOAZ, "1. Prima cifră", [
            ("Tai ultimele două cifre.", 58, MOV, False),
            ("Rămâne 53.", 58, MOV, False),
            ("7 × 7 = 49  încape", 70, MOV, True),
            ("8 × 8 = 64  e prea mult", 70, MOV, True),
        ], "Începe cu 7"),
        (1224, ROZ, "2. Ultima cifră", [
            ("5329 se termină în 9.", 58, MOV, False),
            ("Ce pătrate se termină în 9?", 58, MOV, False),
            ("3 × 3 = 9", 70, MOV, True),
            ("7 × 7 = 49", 70, MOV, True),
        ], "73 sau 77"),
        (2308, PORTOCALIU, "3. Alegerea", [
            ("Prima cifră ori următorul:", 58, MOV, False),
            ("7 × 8 = 56", 70, MOV, True),
            ("53 e mai mic decât 56,", 58, MOV, False),
            ("deci cifra mică.", 58, MOV, False),
        ], "73"),
    ]
    for x, col, titlu, randuri, concluzie in panouri:
        dreptunghi(d, (x, 680), (x + 1060, 1880), col, None, 10, 40)
        text(d, (x + 530, 790), titlu, 74, col, bold=True)
        yy = 900
        for t, px, c, b in randuri:
            h = int(px * 1.75)
            text(d, (x + 530, yy + h / 2), t, px, c, bold=b)
            yy += h
        text(d, (x + 530, 1740), concluzie, 110, col, bold=True)
    text(d, (1754, 2080), "Verific pe abac: 73 × 73 = 5329", 84, VERDE, bold=True)
    text(d, (1754, 2220), "Partea din față mai mică: cifra mică. Egală sau mai mare: cifra mare.", 56, GRI)
    subsol(d, 3508, 2480)
    return img


def ultima_cifra():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "În ce se termină pătratul?", 116, MOV, bold=True)
    text(d, (1754, 275), "Ultima cifră a pătratului vine doar din ultima cifră a numărului", 58, GRI)
    for n in range(1, 10):
        x = 350 + (n - 1) * 351
        col = PERECHE[n]
        text(d, (x, 440), f"{n} × {n}", 64, GRI, bold=True)
        p = str(n * n)
        bucati = ([(p[:-1], MOV)] if len(p) > 1 else []) + [(p[-1], col)]
        poz = rand_colorat(d, x, 580, bucati, 120)
        a, b = poz[-1]
        linie(d, (a - 4, 665), (b + 4, 665), col, 12)
    # tabelul regulilor
    x0, x1, x2 = 560, 1760, 2950
    y0, h = 820, 190
    randuri = [("1", "1 sau 9", ROZ), ("4", "2 sau 8", PORTOCALIU), ("9", "3 sau 7", TURCOAZ),
               ("6", "4 sau 6", VERDE), ("5", "doar 5", MOV), ("2, 3, 7, 8", "niciun pătrat", GRI)]
    text(d, ((x0 + x1) / 2, y0 + 70), "Pătratul se termină în", 58, MOV, bold=True)
    text(d, ((x1 + x2) / 2, y0 + 70), "Rădăcina se termină în", 58, MOV, bold=True)
    y_sus = y0 + 140
    linie(d, (x0, y_sus), (x2, y_sus), MOV, 6)
    linie(d, (x1, y0 + 10), (x1, y_sus + h * len(randuri)), MOV, 6)
    for i, (a, b, col) in enumerate(randuri):
        y = y_sus + i * h
        if i:
            linie(d, (x0, y), (x2, y), GRI_DESCHIS, 4)
        text(d, ((x0 + x1) / 2, y + h / 2), a, 84, col, bold=True)
        text(d, ((x1 + x2) / 2, y + h / 2), b, 84, col, bold=True)
    text(d, (1754, 2260), "În fiecare pereche o cifră e mică (sub 5) și una e mare (peste 5).", 60, MOV)
    subsol(d, 3508, 2480)
    return img


def sub_sau_peste():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "73 sau 77? Sub 75 sau peste?", 116, MOV, bold=True)
    text(d, (1754, 275), "75 e la mijloc: cifra mică stă sub el, cifra mare peste el", 58, GRI)
    xa, xb, ya = 300, 3208, 900

    def x_de(r):
        return xa + (r - 70) / 10 * (xb - xa)

    linie(d, (xa, ya), (xb, ya), MOV, 10)
    for r in range(70, 81):
        mare = r in (70, 73, 75, 77, 80)
        col = {73: TURCOAZ, 75: PORTOCALIU, 77: ROZ}.get(r, MOV if mare else GRI)
        linie(d, (x_de(r), ya - (50 if mare else 30)), (x_de(r), ya + (50 if mare else 30)), col, 10 if mare else 6)
        text(d, (x_de(r), ya - 120), str(r), 88 if mare else 60, col, bold=mare)
        if mare:
            text(d, (x_de(r), ya + 140), str(r * r), 76, col, bold=True)
    text(d, (x_de(70) + 20, ya + 250), "70 × 70", 46, GRI)
    text(d, (x_de(80) - 20, ya + 250), "80 × 80", 46, GRI)
    text(d, (x_de(75), ya + 250), "75 × 75", 46, PORTOCALIU, bold=True)
    text(d, (x_de(73), ya + 250), "73 × 73", 46, TURCOAZ)
    text(d, (x_de(77), ya + 250), "77 × 77", 46, ROZ)
    # acoladele „cifra mică” și „cifra mare”
    dreptunghi(d, (x_de(70.3), 460), (x_de(74.7), 640), TURCOAZ, None, 8, 40)
    text(d, (x_de(72.5), 550), "cifra mică: sub 75", 64, TURCOAZ, bold=True)
    dreptunghi(d, (x_de(75.3), 460), (x_de(79.7), 640), ROZ, None, 8, 40)
    text(d, (x_de(77.5), 550), "cifra mare: peste 75", 64, ROZ, bold=True)
    # scurtătura
    rand_colorat(d, 1754, 1500, [("56", PORTOCALIU), ("25", GRI), ("   fără 25 dă 56, adică 7 × 8", MOV)], 84)
    rand_colorat(d, 1754, 1680, [("53", TURCOAZ), ("29", GRI), ("   fără ultimele două cifre dă 53", MOV)], 84)
    text(d, (1754, 1910), "53 e mai mic decât 56: 5329 e sub 5625, deci rădăcina e sub 75.", 70, MOV, bold=True)
    text(d, (1754, 2090), "Rădăcina e 73.", 100, VERDE, bold=True)
    subsol(d, 3508, 2480)
    return img


def tabelul_patratelor():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Tabelul pătratelor, de la 1 la 31", 92, MOV, bold=True)
    text(d, (1240, 300), "Ori următorul: îl compari cu partea din față.", 52, GRI)
    h = 158
    y_cap = 430
    blocuri = [(110, range(1, 17)), (1290, range(17, 32))]
    col_lat = [240, 420, 420]
    capete = [("numărul", ""), ("ori el", "însuși"), ("ori", "următorul")]
    for x0, numere in blocuri:
        xs = [x0, x0 + col_lat[0], x0 + col_lat[0] + col_lat[1], x0 + sum(col_lat)]
        for i, (a, b) in enumerate(capete):
            xm = (xs[i] + xs[i + 1]) / 2
            if b:
                text(d, (xm, y_cap + 30), a, 44, MOV, bold=True)
                text(d, (xm, y_cap + 85), b, 44, MOV, bold=True)
            else:
                text(d, (xm, y_cap + 58), a, 44, MOV, bold=True)
        y_sus = y_cap + 140
        linie(d, (xs[0], y_sus), (xs[3], y_sus), MOV, 6)
        for i, n in enumerate(numere):
            y = y_sus + i * h
            if i:
                linie(d, (xs[0], y), (xs[3], y), GRI_DESCHIS, 4)
            text(d, ((xs[0] + xs[1]) / 2, y + h / 2), str(n), 66, MOV, bold=True)
            text(d, ((xs[1] + xs[2]) / 2, y + h / 2), str(n * n), 66, TURCOAZ, bold=True)
            text(d, ((xs[2] + xs[3]) / 2, y + h / 2), str(n * (n + 1)), 66, PORTOCALIU, bold=False)
        y_jos = y_sus + len(numere) * h
        linie(d, (xs[1], y_cap), (xs[1], y_jos), GRI, 4)
        linie(d, (xs[2], y_cap), (xs[2], y_jos), GRI, 4)
    text(d, (1240, 3300), "Exemplu: la 15129, partea din față e 151. 144 încape, 169 nu: începe cu 12.", 44, MOV)
    text(d, (1240, 3370), "12 × 13 = 156. 151 e mai mic, deci cifra mică: 123.", 44, MOV)
    subsol(d, 2480, 3508)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Rădăcina care iese exact", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 60, MOV, ancora="lm")
    # 1. pătratele 1-9
    text(d, (160, 440), "1. Scrie cât face fiecare număr înmulțit cu el însuși. Încercuiește ultima cifră.", 46, MOV, bold=True, ancora="lm")
    x0, lat = 160, 240
    y1, y2, y3 = 500, 610, 770
    dreptunghi(d, (x0, y1), (x0 + 9 * lat, y3), MOV, None, 6, 16)
    linie(d, (x0, y2), (x0 + 9 * lat, y2), MOV, 5)
    for k in range(9):
        if k:
            linie(d, (x0 + k * lat, y1), (x0 + k * lat, y3), GRI, 4)
        text(d, (x0 + k * lat + lat / 2, (y1 + y2) / 2), f"{k + 1} × {k + 1}", 54, MOV, bold=True)
    # 2. perechile
    text(d, (160, 870), "2. Completează.", 46, MOV, bold=True, ancora="lm")
    stanga = ["Se termină în 1: rădăcina în ___ sau ___", "Se termină în 4: rădăcina în ___ sau ___",
              "Se termină în 9: rădăcina în ___ sau ___"]
    dreapta = ["Se termină în 6: rădăcina în ___ sau ___", "Se termină în 5: rădăcina în ___",
               "Niciun pătrat nu se termină în ___, ___, ___, ___"]
    for i, (a, b) in enumerate(zip(stanga, dreapta)):
        y = 960 + i * 85
        text(d, (160, y), a, 44, MOV, ancora="lm")
        text(d, (1290, y), b, 44, MOV, ancora="lm")
    # 3. rădăcinile
    text(d, (160, 1290), "3. Află rădăcina. La fiecare rând verifici: înmulțești rădăcina cu ea însăși, pe abac.", 46, MOV, bold=True, ancora="lm")
    coloane = [120, 520, 920, 1360, 1830, 2100, 2360]
    capete = [("numărul", ""), ("partea din față", "prima cifră"), ("ultima cifră", "variantele"),
              ("alegerea", "prima ori următorul"), ("rădăcina", ""), ("verific", "(bifezi)")]
    y_sus, h_cap, h = 1360, 160, 205
    y_jos = y_sus + h_cap + h * len(FISA)
    dreptunghi(d, (coloane[0], y_sus), (coloane[-1], y_jos), MOV, None, 6, 20)
    linie(d, (coloane[0], y_sus + h_cap), (coloane[-1], y_jos - h * len(FISA)), MOV, 6)
    for xc in coloane[1:-1]:
        linie(d, (xc, y_sus), (xc, y_jos), GRI, 4)
    for i, (a, b) in enumerate(capete):
        xm = (coloane[i] + coloane[i + 1]) / 2
        if b:
            text(d, (xm, y_sus + 55), a, 40, MOV, bold=True)
            text(d, (xm, y_sus + 108), b, 36, MOV)
        else:
            text(d, (xm, y_sus + 80), a, 40, MOV, bold=True)
    for j, n in enumerate(FISA):
        y = y_sus + h_cap + j * h
        if j:
            linie(d, (coloane[0], y), (coloane[-1], y), GRI, 3)
        text(d, (coloane[0] + 40, y + h / 2), f"{j + 1}.", 46, GRI, ancora="lm")
        text(d, ((coloane[0] + coloane[1]) / 2 + 40, y + h / 2), str(n), 72, MOV, bold=True)
    text(d, (160, y_jos + 80), "La rândul 8, întâi te întrebi: poate fi pătrat? Dacă nu, scrii „nu e pătrat”.", 44, MOV, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def numere_joc():
    random.seed(409)
    patrate = [r * r for r in JOC_RADACINI]
    random.shuffle(patrate)
    return patrate + INTRUSI


if __name__ == "__main__":
    for n in FISA:
        r = math.isqrt(n)
        print("fișa:", n, "->", r if r * r == n else "nu e pătrat")
    for i, n in enumerate(numere_joc(), 1):
        r = math.isqrt(n)
        print("cartonaș", i, ":", n, "->", r if r * r == n else "intrus")
    n = "4.09 - "
    salveaza([pas_cu_pas()], IESIRE / (n + "1 Radacina lui 5329 pas cu pas"))
    salveaza([ultima_cifra()], IESIRE / (n + "2 In ce se termina patratul"))
    salveaza([sub_sau_peste()], IESIRE / (n + "3 Sub 75 sau peste"))
    salveaza([tabelul_patratelor()], IESIRE / (n + "4 Tabelul patratelor de la 1 la 31"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, radacina care iese exact"))
    salveaza(cartonase(numere_joc(), 170, MOV), IESIRE / (n + "6 Cartonase pentru Stafeta radacinii"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
