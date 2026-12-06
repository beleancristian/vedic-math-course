"""Materialele de printat pentru ghidul 4.12 - Împărțirea după virgulă (restul zecimal în împărțirea directă).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_12.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.12 - Impartirea dupa virgula/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.12 - Impartirea dupa virgula" / "Materiale")


def tablou(d, x0, y0, cifre, n_linie, resturi, cat, rest, pas=190, px=150, taiat=None):
    """Împărțirea pe un rând, continuată după linie.

    cifre: deîmpărțitul urmat de zerourile puse de copil (zerourile ies gri).
    n_linie: câte cifre stau înaintea liniei (linia stă înaintea ultimei cifre a deîmpărțitului).
    resturi, cat: dicționare indice de coloană -> text. În rândul câtului, linia devine virgulă.
    rest: restul de la sfârșit, sub ultima coloană.
    taiat: (indice, cifră) pentru o cifră încercată și tăiată (corecția).
    """
    n = len(cifre)
    xs = [x0 + i * pas + (60 if i >= n_linie else 0) for i in range(n)]
    xl = (xs[n_linie - 1] + xs[n_linie]) / 2
    r1, r2, r3 = y0, y0 + int(px * 1.25), y0 + int(px * 2.4)
    for i, c in enumerate(cifre):
        zero_pus = i >= n_linie + 1
        text(d, (xs[i], r1), c, px, GRI if zero_pus else MOV, bold=True)
    for i, t in resturi.items():
        text(d, (xs[i] - pas * 0.3, r2), t, int(px * 0.6), PORTOCALIU, bold=True)
    for i, t in cat.items():
        text(d, (xs[i], r3), t, px, TURCOAZ, bold=True)
    if rest:
        text(d, (xs[-1] + 10, r3 + int(px * 0.05)), rest, int(px * 0.55), GRI, bold=True)
        text(d, (xs[-1] + 10, r3 + int(px * 0.55)), "rest", 36, GRI)
    linie(d, (xl, r1 - px * 0.6), (xl, r2 + px * 0.45), ROZ, 12)
    # linia devine virgulă, în rândul câtului
    text(d, (xl, r3 + px * 0.2), ",", int(px * 1.1), ROZ, bold=True)
    if taiat:
        i, t = taiat
        x, y = xs[i], r3 + int(px * 0.95)
        text(d, (x, y), t, int(px * 0.6), GRI, bold=True)
        linie(d, (x - px * 0.25, y + px * 0.2), (x + px * 0.25, y - px * 0.2), ROZ, 8)
    return xs


def cadru(d, x0, y0, x1, y1, titlu, col, randuri, cheie=None):
    dreptunghi(d, (x0, y0), (x1, y1), col, None, 8, 36)
    text(d, (x0 + 60, y0 + 85), titlu, 62, col, bold=True, ancora="lm")
    y = y0 + 200
    for t, c in randuri:
        text(d, (x0 + 60, y), t, 60, c, bold=True, ancora="lm")
        y += 96
    if cheie:
        eticheta, valoare = cheie
        text(d, (x1 - 60, y0 + 85), eticheta, 50, GRI, ancora="rm")
        text(d, (x1 - 60, y1 - 100), valoare, 120, col, bold=True, ancora="rm")


def divizor(d, x, y, prima, indicator):
    """Divizorul rupt în două: cifra la care împarți și indicatorul, încadrat."""
    text(d, (x, y), "÷", 120, GRI, bold=True)
    text(d, (x + 130, y), prima, 150, MOV, bold=True)
    dreptunghi(d, (x + 290, y - 105), (x + 470, y + 105), ROZ, None, 8, 24)
    text(d, (x + 380, y), indicator, 150, ROZ, bold=True)
    text(d, (x + 110, y + 170), "împarți", 42, GRI)
    text(d, (x + 400, y + 170), "indicatorul", 42, ROZ)


def legenda(d, x, y):
    text(d, (x, y), "zerourile puse de tine: gri", 44, GRI)
    text(d, (x, y + 70), "resturile mici: portocaliu", 44, PORTOCALIU)
    text(d, (x, y + 140), "câtul: turcoaz", 44, TURCOAZ)


def linia_devine_virgula():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Linia devine virgulă: 382 ÷ 83", 116, MOV, bold=True)
    text(d, (1754, 300), "Nu te oprești la linie. Pui un zero și faci același pas: iese o zecimală.", 60, GRI)
    tablou(d, 330, 800, "3820", 2, {2: "6", 3: "2"}, {1: "4", 2: "6"}, "2", pas=200)
    divizor(d, 380, 1560, "8", "3")
    legenda(d, 650, 1900)
    x0, x1 = 1250, 3350
    cadru(d, x0, 430, x1, 930, "1. Până la linie, ca înainte", ROZ,
          [("3 e mai mic decât 8: pornești de la 38", MOV), ("38 la 8 dă 4, rest 6", MOV)], ("câtul", "4"))
    cadru(d, x0, 980, x1, 1580, "2. Linia devine virgulă", PORTOCALIU,
          [("62 − 3 × 4 = 50", MOV), ("50 la 8 dă 6, rest 2", MOV),
           ("Mă uit înainte: 20 − 3 × 6 = 2, se poate.", VERDE)], ("câtul", "4,6"))
    cadru(d, x0, 1630, x1, 2080, "3. Verific pe abac, fără virgulă", TURCOAZ,
          [("46 × 83 + 2 = 3820", MOV), ("adică 382 cu zeroul pus de mine", GRI)], ("restul", "2"))
    text(d, (1754, 2250), "382 ÷ 83, până la prima zecimală, dă 4,6.", 72, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def corectia_dupa_linie():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "După linie, tot te uiți înainte: 4321 ÷ 73", 108, MOV, bold=True)
    text(d, (1754, 300), "Până la a doua zecimală. La linie, restul 14 nu mai e sfârșitul.", 60, GRI)
    tablou(d, 200, 800, "432100", 3, {2: "8", 3: "4", 4: "7", 5: "4"}, {1: "5", 2: "9", 3: "1", 4: "9"},
           "13", pas=165, px=140, taiat=(3, "2"))
    divizor(d, 380, 1560, "7", "3")
    legenda(d, 650, 1900)
    x0, x1 = 1250, 3350
    cadru(d, x0, 430, x1, 890, "1. Până la linie, ca înainte", ROZ,
          [("43: 6 nu merge, pui 5; 82 − 15 = 67", MOV), ("67 la 7 dă 9, rest 4", MOV)], ("câtul", "59"))
    cadru(d, x0, 930, x1, 1530, "2. La linie nu te oprești", PORTOCALIU,
          [("41 − 3 × 9 = 14. 14 la 7 dă 2?", MOV), ("Mă uit înainte: 0 − 3 × 2 nu se poate.", ROZ),
           ("Pui 1, iar restul mic crește cu 7: 7", MOV)], ("câtul", "59,1"))
    cadru(d, x0, 1570, x1, 2090, "3. Pe primul zero", TURCOAZ,
          [("70 − 3 × 1 = 67; 67 la 7 dă 9, rest 4", MOV),
           ("Mă uit înainte: 40 − 27 = 13, se poate.", VERDE)], ("câtul", "59,19"))
    text(d, (1754, 2220), "4321 ÷ 73, până la a doua zecimală, dă 59,19.", 70, MOV, bold=True)
    text(d, (1754, 2320), "Verific pe abac: 5919 × 73 + 13 = 432100", 58, GRI)
    subsol(d, 3508, 2480)
    return img


def pana_la_sau_rotunjit():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "„Până la” sau „rotunjit”?", 116, MOV, bold=True)
    text(d, (1754, 300), "4321 ÷ 73 dă 59,1917... și tot așa. Câte cifre păstrăm?", 60, GRI)
    # stânga: până la
    dreptunghi(d, (180, 420), (1700, 1180), TURCOAZ, None, 8, 36)
    text(d, (940, 510), "Până la a treia zecimală", 66, TURCOAZ, bold=True)
    text(d, (940, 600), "faci trei zecimale și te oprești", 50, GRI)
    text(d, (940, 800), "59,191", 170, MOV, bold=True)
    text(d, (940, 1020), "a patra nici nu se calculează", 50, GRI)
    # dreapta: rotunjit
    dreptunghi(d, (1810, 420), (3330, 1180), ROZ, None, 8, 36)
    text(d, (2570, 510), "Rotunjit la trei zecimale", 66, ROZ, bold=True)
    text(d, (2570, 600), "faci încă o cifră și te uiți la ea", 50, GRI)
    text(d, (2480, 800), "59,191", 170, MOV, bold=True)
    text(d, (2870, 800), "7", 170, ROZ, bold=True)
    cx = 2870
    dreptunghi(d, (cx - 75, 690), (cx + 75, 910), ROZ, None, 8, 24)
    text(d, (2570, 1020), "7 e 5 sau mai mult: dă 59,192", 58, ROZ, bold=True)
    # regula
    text(d, (1754, 1300), "Cifra în plus e 0, 1, 2, 3 sau 4: o tai, cifrele dinainte rămân la fel.", 64, MOV, bold=True)
    text(d, (1754, 1400), "Cifra în plus e 5, 6, 7, 8 sau 9: o tai, ultima cifră păstrată crește cu 1.", 64, MOV, bold=True)
    # axa
    y, xa, xb = 1700, 700, 2800
    linie(d, (xa - 120, y), (xb + 120, y), GRI, 8)
    for x, t in ((xa, "59,191"), (xb, "59,192")):
        linie(d, (x, y - 50), (x, y + 50), MOV, 10)
        text(d, (x, y + 120), t, 72, MOV, bold=True)
    xp = xa + (xb - xa) * 0.7
    d.ellipse([(xp - 30) * S, (y - 30) * S, (xp + 30) * S, (y + 30) * S], fill=ROZ)
    text(d, (xp, y - 110), "59,1917", 72, ROZ, bold=True)
    text(d, (1754, 1930), "59,1917 e mai aproape de 59,192.", 58, GRI)
    # transportul
    dreptunghi(d, (500, 2020), (3008, 2300), PORTOCALIU, None, 8, 36)
    text(d, (1754, 2105), "Cu transport: 1009 ÷ 41 dă 24,6097...", 60, PORTOCALIU, bold=True)
    text(d, (1754, 2215), "a patra e 7, deci 9 crește: devine 0 și dă 1 mai departe.  Rotunjit: 24,610", 52, MOV)
    subsol(d, 3508, 2480)
    return img


# (deîmpărțit, divizor, zecimale cerute, resturi mici, cât, rest, notă)
FISA = [
    ("382", "83", 1, {2: "6", 3: "2"}, {1: "4", 2: "6"}, "2", "Model"),
    ("355", "43", 1, {}, {}, "", ""),
    ("892", "41", 1, {}, {}, "", ""),
    ("417", "51", 2, {}, {}, "", ""),
    ("19", "62", 2, {}, {}, "", "Câtul începe cu 0,"),
    ("8765", "41", 2, {}, {}, "", "Atenție: o corecție"),
    ("1009", "41", 2, {}, {}, "", "Atenție: o corecție"),
]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Împărțirea după virgulă", 100, MOV, bold=True)
    text(d, (160, 300), "Numele: ______________________", 56, MOV, ancora="lm")
    text(d, (160, 400), "Zerourile gri sunt puse deja. Resturile mici le scrii în căsuțele mici,", 46, MOV, ancora="lm")
    text(d, (160, 465), "câtul pe rândul de jos. Unde era linia, pui virgula.", 46, MOV, ancora="lm")
    text(d, (160, 540), "Verific: câtul fără virgulă ori împărțitorul, plus restul, dă deîmpărțitul cu zerourile lui.",
         36, GRI, ancora="lm")
    y0, pas_y = 640, 390
    for r, (nr, dv, k, resturi, cat, rest, nota) in enumerate(FISA):
        y = y0 + r * pas_y
        model = r == 0
        col = GRI if model else MOV
        if r == 1:
            linie(d, (160, y - 40), (2320, y - 40), GRI_DESCHIS, 4)
        text(d, (160, y + 50), f"{nr} ÷ {dv}", 80, col, bold=True, ancora="lm")
        text(d, (160, y + 140), "până la prima zecimală" if k == 1 else "până la a doua zecimală",
             38, GRI, ancora="lm")
        text(d, (160, y + 200), f"împart la {dv[0]}, indicatorul {dv[1]}", 36, GRI, ancora="lm")
        if nota:
            culoare = ROZ if nota.startswith("Atenție") else GRI
            text(d, (160, y + 270), nota, 38, culoare, bold=True, ancora="lm")
        cifre = nr + "0" * k
        n, nl = len(cifre), len(nr) - 1
        x0, pas = 820, 150
        xs = [x0 + i * pas + (110 if i >= nl else 0) for i in range(n)]
        xl = (xs[nl - 1] + xs[nl]) / 2
        for i, c in enumerate(cifre):
            text(d, (xs[i], y + 50), c, 90, GRI if (i > nl or model) else MOV, bold=True)
        for i in range(1, n):
            dreptunghi(d, (xs[i] - 108, y + 115), (xs[i] - 40, y + 185), GRI, None, 4, 12)
            if i in resturi:
                text(d, (xs[i] - 74, y + 150), resturi[i], 50, GRI, bold=True)
        for i in range(n - 1):
            dreptunghi(d, (xs[i] - 55, y + 210), (xs[i] + 55, y + 320), GRI if model else MOV, None, 5, 16)
            if i in cat:
                text(d, (xs[i], y + 265), cat[i], 74, GRI, bold=True)
        # restul, sub ultima coloană
        dreptunghi(d, (xs[-1] - 55, y + 210), (xs[-1] + 85, y + 320), GRI if model else ROZ, None, 5, 16)
        if rest:
            text(d, (xs[-1] + 15, y + 265), rest, 64, GRI, bold=True)
        text(d, (xs[-1] + 100, y + 265), "rest", 30, GRI, ancora="lm")
        linie(d, (xl, y - 10), (xl, y + 190), GRI if model else ROZ, 8)
        text(d, (xl, y + 285), ",", 110, GRI if model else ROZ, bold=True)
        xv = 1900
        text(d, (xv, y + 70), "Verific:", 38, GRI, ancora="lm")
        if model:
            text(d, (xv, y + 160), f"46 × {dv} + 2", 46, GRI, ancora="lm")
        else:
            text(d, (xv, y + 160), f"___ × {dv} + ___", 46, col, ancora="lm")
        text(d, (xv, y + 240), f"trebuie să dea {cifre}", 34, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


# (lei, copii, cu corecție, cu trei zecimale, rotunjit, unde)
BANCHERI = [
    (965, 41, False, "23,536", "23,54", "a treia e 6: în sus"),
    (343, 81, False, "4,234", "4,23", "a treia e 4: în jos"),
    (380, 74, False, "5,135", "5,14", "a treia e 5: în sus"),
    (904, 71, False, "12,732", "12,73", "a treia e 2: în jos"),
    (236, 92, False, "2,565", "2,57", "a treia e 5: în sus"),
    (265, 64, False, "4,140", "4,14", "a treia e 0: în jos"),
    (566, 73, True, "7,753", "7,75", "corecția: la prima cifră a câtului (8 nu, 7)"),
    (585, 41, True, "14,268", "14,27", "corecția: la a doua zecimală (7 nu, 6)"),
    (582, 41, True, "14,195", "14,20", "corecția: la prima zecimală (2 nu, 1); transport"),
    (986, 42, True, "23,476", "23,48", "corecții: la prima și a doua zecimală"),
]


def cartonase_bancherii():
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 1080, 560, 120, 40
    for k, (lei, copii, corr, trei, rot, nota) in enumerate(BANCHERI):
        x = marg + (k % 2) * (lat + spatiu)
        y = 170 + (k // 2) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + 50, y + 60), f"{k + 1}", 44, GRI, bold=True, ancora="lm")
        if corr:
            text(d, (x + lat - 50, y + 60), "corecție!", 44, ROZ, bold=True, ancora="rm")
        text(d, (x + lat / 2, y + 170), f"{lei} lei", 120, MOV, bold=True)
        text(d, (x + lat / 2, y + 290), f"la {copii} de copii", 64, MOV, bold=True)
        linie(d, (x + 60, y + 360), (x + lat - 60, y + 360), GRI_DESCHIS, 4)
        text(d, (x + lat / 2, y + 420), f"{trei}, rotunjit {rot} lei", 50, TURCOAZ, bold=True)
        text(d, (x + lat / 2, y + 495), nota, 34, GRI)
    text(d, (1240, 3240), "Se decupează pe liniile gri. Jos, pentru profesor: câtul cu trei zecimale,", 40, GRI)
    text(d, (1240, 3300), "suma rotunjită la bani și unde vine corecția.", 40, GRI)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "4.12 - "
    salveaza([linia_devine_virgula()], IESIRE / (n + "1 Linia devine virgula, 382 impartit la 83"))
    salveaza([corectia_dupa_linie()], IESIRE / (n + "2 Dupa linie, 4321 impartit la 73"))
    salveaza([pana_la_sau_rotunjit()], IESIRE / (n + "3 Pana la sau rotunjit"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, dupa virgula"))
    salveaza([cartonase_bancherii()], IESIRE / (n + "5 Cartonase pentru jocul Bancherii"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
