"""Materialele de printat pentru ghidul 3.07 - Împărțirea pe un rând (împărțirea directă).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_07.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.07 - Impartirea pe un rand/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.07 - Impartirea pe un rand" / "Materiale")


def tablou(d, x0, y0, cifre, resturi, cat, rest, pas=190, px=150, culoare=MOV, cul_rest=PORTOCALIU,
           cul_cat=TURCOAZ, taiat=None):
    """Împărțirea scrisă pe un rând: deîmpărțitul, resturile mici sub cifre, câtul și restul.

    resturi și cat: dicționare indice de cifră -> text. Linia stă înaintea ultimei cifre.
    taiat: (indice, cifră) pentru o cifră a câtului încercată și tăiată (corecția).
    """
    n = len(cifre)
    xs = [x0 + i * pas for i in range(n)]
    xs[-1] += 60  # ultima cifră stă dincolo de linie
    xl = (xs[-2] + xs[-1]) / 2
    r1, r2, r3 = y0, y0 + int(px * 1.25), y0 + int(px * 2.4)
    for i, c in enumerate(cifre):
        text(d, (xs[i], r1), c, px, culoare, bold=True)
    for i, t in resturi.items():
        text(d, (xs[i] - pas * 0.28, r2), t, int(px * 0.6), cul_rest, bold=True)
    for i, t in cat.items():
        text(d, (xs[i], r3), t, px, cul_cat, bold=True)
    text(d, (xs[-1] + 20, r3), rest, px, cul_cat, bold=True)
    linie(d, (xl, r1 - px * 0.6), (xl, r3 + px * 0.6), ROZ, 12)
    if taiat:
        i, t = taiat
        x, y = xs[i] - pas * 0.62, r3 + int(px * 0.1)
        text(d, (x, y), t, int(px * 0.6), GRI, bold=True)
        linie(d, (x - px * 0.25, y + px * 0.2), (x + px * 0.25, y - px * 0.2), ROZ, 8)
    return xs


def cadru(d, x0, y0, x1, y1, titlu, col, randuri, cheie=None):
    dreptunghi(d, (x0, y0), (x1, y1), col, None, 8, 36)
    text(d, (x0 + 60, y0 + 85), titlu, 62, col, bold=True, ancora="lm")
    y = y0 + 200
    for t, c in randuri:
        text(d, (x0 + 60, y), t, 64, c, bold=True, ancora="lm")
        y += 100
    if cheie:
        eticheta, valoare = cheie
        text(d, (x1 - 60, y0 + 85), eticheta, 50, GRI, ancora="rm")
        text(d, (x1 - 60, y1 - 110), valoare, 130, col, bold=True, ancora="rm")


def divizor(d, x, y, prima, indicator):
    """Divizorul rupt în două: cifra la care împarți și indicatorul, încadrat."""
    text(d, (x, y), "÷", 120, GRI, bold=True)
    text(d, (x + 130, y), prima, 150, MOV, bold=True)
    dreptunghi(d, (x + 290, y - 105), (x + 470, y + 105), ROZ, None, 8, 24)
    text(d, (x + 380, y), indicator, 150, ROZ, bold=True)
    text(d, (x + 110, y + 170), "împarți", 42, GRI)
    text(d, (x + 400, y + 170), "indicatorul", 42, ROZ)


def pe_pasi_986_42():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Împărțirea pe un rând: 986 ÷ 42", 116, MOV, bold=True)
    text(d, (1754, 300), "Împarți doar la 4. Indicatorul 2 îl scazi la fiecare pas.", 62, GRI)
    tablou(d, 330, 800, "986", {1: "1", 2: "2"}, {0: "2", 1: "3"}, "20")
    divizor(d, 380, 1580, "4", "2")
    text(d, (650, 1960), "resturile mici: portocaliu", 44, PORTOCALIU)
    text(d, (650, 2030), "câtul și restul: turcoaz", 44, TURCOAZ)
    x0, x1 = 1250, 3350
    cadru(d, x0, 450, x1, 850, "1. Prima cifră", ROZ,
          [("9 la 4 dă 2, rest 1", MOV)], ("câtul", "2"))
    cadru(d, x0, 900, x1, 1500, "2. Cifra următoare", PORTOCALIU,
          [("Restul 1 în fața lui 8: 18", MOV), ("Scazi indicatorul: 18 − 2 × 2 = 14", MOV),
           ("14 la 4 dă 3, rest 2", MOV)], ("câtul", "23"))
    cadru(d, x0, 1550, x1, 2050, "3. Dincolo de linie", TURCOAZ,
          [("Restul 2 în fața lui 6: 26", MOV), ("Scazi: 26 − 2 × 3 = 20", MOV)], ("restul", "20"))
    text(d, (1754, 2230), "986 ÷ 42 dă 23 rest 20.   Verificare: 23 × 42 + 20 = 986", 70, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def corectia_4321_73():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Corecția: 4321 ÷ 73", 116, MOV, bold=True)
    text(d, (1754, 300), "Înainte să scrii o cifră a câtului, te uiți la pasul care urmează.", 62, GRI)
    tablou(d, 250, 800, "4321", {2: "8", 3: "4"}, {1: "5", 2: "9"}, "14", pas=175, taiat=(1, "6"))
    divizor(d, 380, 1580, "7", "3")
    text(d, (650, 1960), "4 e mai mic decât 7: pornești de la 43", 44, GRI)
    x0, x1 = 1250, 3350
    cadru(d, x0, 450, x1, 1000, "1. 43 la 7 dă 6, rest 1?", ROZ,
          [("Mă uit înainte: 12 − 3 × 6 nu se poate.", ROZ), ("Scriu 5, iar restul crește cu 7: 8", MOV)],
          ("câtul", "5"))
    cadru(d, x0, 1050, x1, 1550, "2. Cifra următoare", PORTOCALIU,
          [("82 − 3 × 5 = 67; 67 la 7 dă 9, rest 4", MOV), ("Mă uit înainte: 41 − 3 × 9 = 14, se poate.", VERDE)],
          ("câtul", "59"))
    cadru(d, x0, 1600, x1, 2050, "3. Dincolo de linie", TURCOAZ,
          [("Restul 4 în fața lui 1: 41", MOV), ("41 − 3 × 9 = 14", MOV)], ("restul", "14"))
    text(d, (1754, 2200), "Regula: cifra câtului scade cu 1, restul mic crește cu 7.", 70, ROZ, bold=True)
    text(d, (1754, 2310), "4321 ÷ 73 dă 59 rest 14.   Verificare: 59 × 73 + 14 = 4321", 58, MOV)
    subsol(d, 3508, 2480)
    return img


# (deîmpărțit, divizor, resturi mici, cât, rest, cu corecție)
FISA = [
    ("986", "42", {1: "1", 2: "2"}, {0: "2", 1: "3"}, "20", False),
    ("819", "31", {}, {}, "", False),
    ("734", "22", {}, {}, "", False),
    ("5056", "41", {}, {}, "", False),
    ("9387", "42", {}, {}, "", False),
    ("1417", "23", {}, {}, "", True),
    ("5278", "45", {}, {}, "", True),
]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Împărțirea pe un rând", 104, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 430), "Linia stă înaintea ultimei cifre. Resturile mici le scrii", 50, MOV, ancora="lm")
    text(d, (160, 500), "în căsuțele mici, câtul și restul pe rândul de jos.", 50, MOV, ancora="lm")
    text(d, (160, 570), "La fiecare pas: pun restul în față, scad indicatorul ori ultima cifră a câtului, împart.",
         40, GRI, ancora="lm")
    y0, pas_y = 700, 390
    for r, (nr, dv, resturi, cat, rest, corectie) in enumerate(FISA):
        y = y0 + r * pas_y
        model = r == 0
        col = GRI if model else MOV
        if r == 1:
            linie(d, (160, y - 40), (2320, y - 40), GRI_DESCHIS, 4)
        text(d, (160, y + 60), f"{nr} ÷ {dv}", 84, col, bold=True, ancora="lm")
        text(d, (160, y + 160), f"împart la {dv[0]}, indicatorul {dv[1]}", 38, GRI, ancora="lm")
        if model:
            text(d, (160, y + 230), "Model", 40, GRI, bold=True, ancora="lm")
        if corectie:
            text(d, (160, y + 230), "Atenție: o corecție", 40, ROZ, bold=True, ancora="lm")
        n = len(nr)
        x0, pas = 1000, 170
        xs = [x0 + i * pas for i in range(n)]
        xs[-1] += 130  # loc pentru linie, înaintea căsuței mici de sub ultima cifră
        xl = (xs[-2] + xs[-1]) / 2
        for i, c in enumerate(nr):
            text(d, (xs[i], y + 50), c, 96, col, bold=True)
        # căsuțele mici pentru resturi: sub fiecare cifră, în afară de prima
        for i in range(1, n):
            dreptunghi(d, (xs[i] - 125, y + 115), (xs[i] - 45, y + 195), GRI, None, 4, 12)
            if i in resturi:
                text(d, (xs[i] - 85, y + 155), resturi[i], 56, GRI, bold=True)
        # rândul câtului și căsuța restului
        for i in range(n - 1):
            dreptunghi(d, (xs[i] - 60, y + 215), (xs[i] + 60, y + 335), MOV if not model else GRI, None, 5, 16)
            if i in cat:
                text(d, (xs[i], y + 275), cat[i], 80, GRI, bold=True)
        dreptunghi(d, (xs[-1] - 50, y + 215), (xs[-1] + 190, y + 335), ROZ if not model else GRI, None, 5, 16)
        if rest:
            text(d, (xs[-1] + 70, y + 275), rest, 80, GRI, bold=True)
        linie(d, (xl, y - 10), (xl, y + 335), ROZ if not model else GRI, 8)
        text(d, (xs[-1] + 210, y + 275), "rest", 36, GRI, ancora="lm")
        # verificarea, scrisă de copil
        xv = 2000
        text(d, (xv, y + 90), "Verific:", 40, GRI, ancora="lm")
        text(d, (xv, y + 180), f"___ × {dv} + ___", 46, col, ancora="lm")
        text(d, (xv, y + 260), f"trebuie să dea {nr}", 36, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


# (deîmpărțit, divizor, cât, rest, corecții, numerele de pe hârtie)
ECOU = [
    (704, 53, 13, 15, 0, "20 → 17, apoi 24 → 15"),
    (942, 51, 18, 24, 0, "44 → 43, apoi 32 → 24"),
    (3945, 55, 71, 40, 0, "39, 44 → 9, apoi 45 → 40"),
    (2271, 61, 37, 14, 0, "22, 47 → 44, apoi 21 → 14"),
    (6072, 53, 114, 30, 0, "10 → 7, 27 → 24, apoi 42 → 30"),
    (3753, 52, 72, 9, 0, "37, 25 → 11, apoi 13 → 9"),
    (5552, 65, 85, 27, 1, "55: 9 nu, 8; 75 → 35, apoi 52 → 27"),
    (3659, 24, 152, 11, 1, "16 → 12: 6 nu, 5; 25 → 5, apoi 19 → 11"),
    (3401, 55, 61, 46, 1, "34, 40 → 10: 2 nu, 1; apoi 51 → 46"),
    (8053, 64, 125, 53, 1, "20 → 16, 45 → 37: 6 nu, 5; apoi 73 → 53"),
]


def cartonase_ecou():
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 1080, 560, 120, 40
    for k, (nr, dv, cat, rest, corr, drum) in enumerate(ECOU):
        x = marg + (k % 2) * (lat + spatiu)
        y = 170 + (k // 2) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + 50, y + 60), f"{k + 1}", 44, GRI, bold=True, ancora="lm")
        if corr:
            text(d, (x + lat - 50, y + 60), "corecție!", 44, ROZ, bold=True, ancora="rm")
        text(d, (x + lat / 2, y + 220), f"{nr} ÷ {dv}", 150, MOV, bold=True)
        linie(d, (x + 60, y + 350), (x + lat - 60, y + 350), GRI_DESCHIS, 4)
        text(d, (x + lat / 2, y + 415), f"Câtul {cat}, restul {rest}", 52, TURCOAZ, bold=True)
        text(d, (x + lat / 2, y + 495), drum, 36, GRI)
    text(d, (1240, 3240), "Se decupează pe liniile gri. Jos, pentru profesor și arbitri: răspunsul", 40, GRI)
    text(d, (1240, 3300), "și numerele de pe hârtie (înainte → după scăderea indicatorului).", 40, GRI)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "3.07 - "
    salveaza([pe_pasi_986_42()], IESIRE / (n + "1 Pe un rand, 986 impartit la 42"))
    salveaza([corectia_4321_73()], IESIRE / (n + "2 Corectia, 4321 impartit la 73"))
    salveaza([fisa_copilului()], IESIRE / (n + "3 Fisa copilului, pe un rand"))
    salveaza([cartonase_ecou()], IESIRE / (n + "4 Cartonase pentru jocul Ecoul"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
