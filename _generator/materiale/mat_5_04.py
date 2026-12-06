"""Materialele de printat pentru ghidul 5.04 - Factorizarea trinoamelor simple (Crucea pe dos).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_5_04.py``.
Scrie în `Ghiduri de predare/Treapta 5/5.04 - Crucea pe dos/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   cartonase, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 5"
          / "5.04 - Crucea pe dos" / "Materiale")


def latime(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def rand(d, cx, y, bucati, px, bold=True):
    """Un rând centrat în cx, cu bucăți de culori diferite: [(text, culoare), ...]."""
    total = sum(latime(t, px, bold) for t, _ in bucati)
    x = cx - total / 2
    for t, col in bucati:
        text(d, (x, y), t, px, col, bold=bold, ancora="lm")
        x += latime(t, px, bold)


def sageata(d, a, b, culoare, grosime=14, varf=50):
    """Săgeată orizontală de la a la b (spre dreapta dacă b e la dreapta lui a, altfel spre stânga)."""
    semn = 1 if b[0] > a[0] else -1
    linie(d, a, (b[0] - semn * varf, b[1]), culoare, grosime)
    d.polygon([((b[0] - semn * varf) * S, (b[1] - varf * 0.7) * S), (b[0] * S, b[1] * S),
               ((b[0] - semn * varf) * S, (b[1] + varf * 0.7) * S)], fill=culoare)


# ---------------------------------------------------------------- 1. crucea pe dos

def crucea_pe_dos():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Crucea pe dos", 120, MOV, bold=True)
    text(d, (1754, 300), "Crucea cu litere, citită de la rezultat înapoi", 62, GRI)
    # sus: parantezele și trinomul, cu săgeata dus-întors
    rand(d, 900, 620, [("(x + ", MOV), ("3", TURCOAZ), (")(x + ", MOV), ("5", TURCOAZ), (")", MOV)], 130)
    rand(d, 2640, 620, [("x²", ROZ), (" + ", MOV), ("8x", PORTOCALIU), (" + ", MOV), ("15", TURCOAZ)], 130)
    sageata(d, (1560, 560), (1990, 560), GRI, 12, 44)
    text(d, (1775, 480), "Crucea cu litere", 44, GRI)
    sageata(d, (1990, 700), (1560, 700), ROZ, 16, 50)
    text(d, (1775, 790), "Crucea pe dos", 52, ROZ, bold=True)
    # jos: cele trei bucăți ale crucii
    panouri = [
        (640, ROZ, "Primul cu primul", ["x ori x", "dă x²"], "parantezele încep cu x"),
        (1754, PORTOCALIU, "Mijlocul e suma", ["3x + 5x = 8x", "3 + 5 = 8"], "adunate dau mijlocul"),
        (2868, TURCOAZ, "Ultimul cu ultimul", ["3 × 5 = 15"], "înmulțite dau sfârșitul"),
    ]
    for cx, col, titlu, randuri, jos in panouri:
        dreptunghi(d, (cx - 500, 960), (cx + 500, 1900), col, None, 8, 40)
        text(d, (cx, 1070), titlu, 70, col, bold=True)
        y = 1330 if len(randuri) == 2 else 1400
        for t in randuri:
            text(d, (cx, y), t, 96, MOV, bold=True)
            y += 150
        text(d, (cx, 1790), jos, 54, GRI)
    text(d, (1754, 2100), "Caut două numere: înmulțite dau 15, adunate dau 8.", 76, MOV, bold=True)
    text(d, (1754, 2220), "3 și 5, deci x² + 8x + 15 = (x + 3)(x + 5)", 64, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 2. proba cu 1 și cu 10

def proba():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Proba cu 1 și cu 10", 120, MOV, bold=True)
    text(d, (1754, 310), "Pui un număr în locul lui x, în ambele părți. Trebuie să iasă la fel.", 62, GRI)
    text(d, (1754, 500), "x² + 8x + 15  și  (x + 3)(x + 5)", 100, MOV, bold=True)
    panouri = [
        (990, TURCOAZ, "x = 1", ["1 + 8 + 15 = 24", "(1 + 3) × (1 + 5)", "4 × 6 = 24"],
         ["Aduni doar numerele.", "E cea mai rapidă."]),
        (2518, PORTOCALIU, "x = 10", ["100 + 80 + 15 = 195", "(10 + 3) × (10 + 5)", "13 × 15 = 195"],
         ["O înmulțire obișnuită, pe abac.", "Cu minus în trinom, alegi 10."]),
    ]
    for cx, col, titlu, randuri, jos in panouri:
        dreptunghi(d, (cx - 680, 660), (cx + 680, 2060), col, None, 8, 40)
        text(d, (cx, 790), titlu, 110, col, bold=True)
        y = 1050
        for i, t in enumerate(randuri):
            text(d, (cx, y), t, 88, MOV if i != 1 else GRI, bold=True)
            y += 170 if i != 1 else 150
        linie(d, (cx - 480, 1570), (cx + 480, 1570), GRI_DESCHIS, 6)
        y = 1700
        for t in jos:
            text(d, (cx, y), t, 60, col, bold=True)
            y += 100
    text(d, (1754, 2220), "Au ieșit la fel: parantezele sunt bune.", 72, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 3. semnele

def semnele():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Semnele: te uiți întâi la sfârșit", 116, MOV, bold=True)
    text(d, (1754, 300), "Plus ori plus dă plus, minus ori minus dă plus, plus ori minus dă minus", 58, GRI)
    randuri = [
        (VERDE, "+ la sfârșit, + la mijloc", "amândouă cu plus", ["x² + 8x + 15 = (x + 3)(x + 5)"]),
        (TURCOAZ, "+ la sfârșit, − la mijloc", "amândouă cu minus", ["x² − 9x + 18 = (x − 3)(x − 6)"]),
        (ROZ, "− la sfârșit", "semne diferite: cauți diferența,\nnumărul mare ia semnul mijlocului",
         ["x² + 4x − 21 = (x + 7)(x − 3)", "x² − x − 42 = (x + 6)(x − 7)"]),
    ]
    y0 = 440
    for col, regula, ce, exemple in randuri:
        inalt = 520 if len(exemple) == 2 else 440
        dreptunghi(d, (170, y0), (3338, y0 + inalt), col, None, 8, 40)
        cy = y0 + inalt / 2
        text(d, (260, cy - 70), regula, 72, col, bold=True, ancora="lm")
        linii_ce = ce.split("\n")
        yy = cy + 40 if len(linii_ce) == 1 else cy + 20
        for t in linii_ce:
            text(d, (260, yy), t, 60, MOV, ancora="lm")
            yy += 85
        ye = cy - (len(exemple) - 1) * 70
        for e in exemple:
            text(d, (2360, ye), e, 76, MOV, bold=True)
            ye += 140
        y0 += inalt + 50
    text(d, (1754, 2250), "La x² − x − 42, mijlocul e −1x: cauți diferența 1.", 64, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 4. număr în fața lui x²

def proportional():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Cu un număr în fața lui x²: 2x² + 7x + 3", 110, MOV, bold=True)
    text(d, (1754, 290), "Nivelul greu. Ideea e tot crucea, cu un pas în plus la început.", 60, GRI)
    pasi = [
        (ROZ, "1. Primul ori ultimul", ["2 × 3 = 6", "Caut două bucăți:", "înmulțite 6, adunate 7"], "1 și 6"),
        (PORTOCALIU, "2. Primul față de o bucată", ["2 față de 1"], "(2x + 1)"),
        (TURCOAZ, "3. Primul cu primul,\nultimul cu ultimul", ["2x² : 2x = x", "3 : 1 = 3"], "(x + 3)"),
        (VERDE, "4. Rezultatul", ["Proba cu x = 1:", "2 + 7 + 3 = 12", "3 × 4 = 12"], "(2x + 1)(x + 3)"),
    ]
    lat, spatiu = 770, 36
    x0 = (3508 - 4 * lat - 3 * spatiu) / 2
    for k, (col, titlu, randuri, rezultat) in enumerate(pasi):
        x = x0 + k * (lat + spatiu)
        cx = x + lat / 2
        dreptunghi(d, (x, 420), (x + lat, 1760), col, None, 8, 36)
        yt = 530
        for t in titlu.split("\n"):
            text(d, (cx, yt), t, 54, col, bold=True)
            yt += 75
        y = 820
        for t in randuri:
            mic = len(t) > 14
            text(d, (cx, y), t, 58 if mic else 80, MOV, bold=not mic)
            y += 120
        px = 80 if len(rezultat) > 10 else 110
        text(d, (cx, 1440), rezultat, px, col, bold=True)
        if k == 1:
            text(d, (cx, 1600), "prima paranteză", 52, GRI)
        if k == 2:
            text(d, (cx, 1600), "a doua paranteză", 52, GRI)
    text(d, (1754, 1960), "Merge și cu cealaltă bucată: 2 față de 6 e ca 1 față de 3, deci (x + 3).", 60, MOV, bold=True)
    text(d, (1754, 2090), "Raportul se simplifică întâi, ca o fracție.", 60, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 5. fișa copilului

FISA = ["x² + 9x + 20", "x² + 11x + 24", "x² + 10x + 16", "x² + 6x + 4",
        "x² − 8x + 12", "x² + 3x − 10", "x² − 2x − 24"]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Crucea pe dos", 110, MOV, bold=True)
    text(d, (160, 330), "Numele: ______________________", 58, MOV, ancora="lm")
    instr = ["1. Caută două numere: înmulțite dau sfârșitul, adunate dau mijlocul.",
             "2. Scrie-le în paranteze, cu semnele lor.",
             "3. Fă proba: cu x = 1 când totul e plus, cu x = 10 când ai minus.",
             "Atenție: unul dintre trinoame nu se desface. Care?"]
    y = 440
    for i, t in enumerate(instr):
        text(d, (160, y), t, 48, MOV, bold=(i == 3), ancora="lm")
        y += 72
    y = 800
    # modelul, în gri
    text(d, (160, y - 30), "Model:", 42, GRI, bold=True, ancora="lm")
    text(d, (160, y + 60), "x² + 7x + 10 = (x + 2)(x + 5)", 72, GRI, bold=True, ancora="lm")
    text(d, (160, y + 170), "proba cu x = 1:   1 + 7 + 10 = 18   și   3 × 6 = 18", 48, GRI, ancora="lm")
    linie(d, (160, y + 250), (2320, y + 250), GRI_DESCHIS, 4)
    y += 330
    for t in FISA:
        text(d, (160, y + 40), t + "  =  (x ______)(x ______)", 70, MOV, bold=True, ancora="lm")
        text(d, (160, y + 150), "proba cu x = ____ :   ______________   și   ______________", 48, GRI, ancora="lm")
        y += 320
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "5.04 - "
    salveaza([crucea_pe_dos()], IESIRE / (n + "1 Crucea pe dos"))
    salveaza([proba()], IESIRE / (n + "2 Proba cu 1 si cu 10"))
    salveaza([semnele()], IESIRE / (n + "3 Semnele"))
    salveaza([proportional()], IESIRE / (n + "4 Numar in fata lui x la patrat, 2x2 plus 7x plus 3"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, crucea pe dos"))
    salveaza(cartonase(list(range(1, 10)) * 2, 300, MOV), IESIRE / (n + "6 Cartonase pentru Fabrica de trinoame"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
