"""Materialele de printat pentru ghidul 5.05 - Când suma e aceeași, e zero.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_5_05.py``.
Scrie în `Ghiduri de predare/Treapta 5/5.05 - Cand suma e aceeasi, e zero/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 5"
          / "5.05 - Cand suma e aceeasi, e zero" / "Materiale")


# --- ecuații cu fracții puse una peste alta -------------------------------------------------
# O ecuație e o listă de bucăți: un șir de caractere se scrie pe rând, iar ("f", sus, jos) e o fracție.

def latime(bucati, px, bold=True):
    total = 0
    for b in bucati:
        if isinstance(b, tuple):
            f = font(px * 0.8, bold)
            total += max(f.getlength(b[1]), f.getlength(b[2])) / S + px * 0.3
        else:
            total += font(px, bold).getlength(b) / S
    return total


def ecuatie(d, cx, cy, bucati, px, col=MOV, bold=True, ancora="m"):
    """Scrie ecuația centrată pe (cx, cy); cu ancora="l" pornește din cx."""
    x = cx - latime(bucati, px, bold) / 2 if ancora == "m" else cx
    for b in bucati:
        if isinstance(b, tuple):
            f = font(px * 0.8, bold)
            w = max(f.getlength(b[1]), f.getlength(b[2])) / S + px * 0.3
            mij = x + w / 2
            text(d, (mij, cy - px * 0.52), b[1], px * 0.8, col, bold=bold)
            linie(d, (x + px * 0.08, cy), (x + w - px * 0.08, cy), col, max(4, px * 0.07))
            text(d, (mij, cy + px * 0.55), b[2], px * 0.8, col, bold=bold)
            x += w
        else:
            text(d, (x, cy), b, px, col, bold=bold, ancora="lm")
            x += font(px, bold).getlength(b) / S


def f(sus, jos):
    return ("f", sus, jos)


# --- 1. Nouă cutii cât șapte cutii -------------------------------------------------------------

def cutie(d, x, y, w=150, h=120, col=PORTOCALIU):
    dreptunghi(d, (x, y), (x + w, y + h), col, None, 10, 12)
    linie(d, (x - 12, y), (x + w + 12, y), col, 14)
    text(d, (x + w / 2, y + h / 2 + 6), "?", 70, col, bold=True)


def cutiile():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Nouă cutii cât șapte cutii", 120, MOV, bold=True)
    text(d, (1754, 300), "În toate cutiile e același număr de bomboane. Câte sunt într-o cutie?", 60, GRI)
    # stânga: 9 cutii, 3 pe 3
    for i in range(9):
        cutie(d, 420 + (i % 3) * 230, 480 + (i // 3) * 190)
    text(d, (1754, 760), "=", 200, MOV, bold=True)
    # dreapta: 7 cutii, 4 + 3
    for i in range(7):
        rand, col = divmod(i, 4)
        x = 2250 + col * 230 + (115 if rand == 1 else 0)
        cutie(d, x, 530 + rand * 230)
    text(d, (765, 1140), "9 cutii", 70, MOV, bold=True)
    text(d, (2595, 1140), "7 cutii", 70, MOV, bold=True)
    dreptunghi(d, (360, 1290), (3148, 2230), GRI_DESCHIS, GRI_DESCHIS, 4, 40)
    text(d, (1754, 1410), "9 × cutia = 7 × cutia", 100, MOV, bold=True)
    text(d, (1754, 1560), "Merge doar dacă cutia e goală: cutia = 0.", 76, ROZ, bold=True)
    ecuatie(d, 1754, 1780, ["5(x − 4) = 3(x − 4)"], 92, MOV)
    text(d, (1754, 1930), "Cutia e x − 4. Deci x − 4 = 0 și x = 4.", 72, TURCOAZ, bold=True)
    text(d, (1754, 2080), "Verific: 5 × 0 = 0 și 3 × 0 = 0.", 64, MOV)
    subsol(d, 3508, 2480)
    return img


# --- 2. Încercăm numere ---------------------------------------------------------------------------

def incercam_numere():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Încercăm numere", 120, MOV, bold=True)
    ecuatie(d, 1754, 330, ["(x + 7)(x + 9)   și   (x + 3)(x + 21)"], 80, GRI)
    coloane = [(560, "x"), (1260, "(x + 7)(x + 9)"), (2120, "(x + 3)(x + 21)"), (2900, "diferența")]
    y0, h = 480, 300
    for cx, titlu in coloane:
        text(d, (cx, y0 + 90), titlu, 70, MOV, bold=True)
    linie(d, (360, y0 + 180), (3150, y0 + 180), MOV, 8)
    randuri = []
    for x in range(4):
        a, b = (x + 7) * (x + 9), (x + 3) * (x + 21)
        randuri.append((x, f"{x + 7} × {x + 9} = {a}", f"{x + 3} × {x + 21} = {b}", b - a))
    for i, (x, st, dr, dif) in enumerate(randuri):
        y = y0 + 180 + h // 2 + i * h
        if x == 0:
            dreptunghi(d, (380, y - h / 2 + 20), (3130, y + h / 2 - 20), ROZ, None, 10, 30)
        col = ROZ if x == 0 else MOV
        text(d, (560, y), str(x), 90, col, bold=True)
        text(d, (1260, y), st, 76, col, bold=True)
        text(d, (2120, y), dr, 76, col, bold=True)
        text(d, (2900, y), str(dif), 90, col if x == 0 else TURCOAZ, bold=True)
    text(d, (1754, 1920), "Doar la x = 0 cele două părți sunt la fel: 7 × 9 și 3 × 21 dau 63.", 66, ROZ, bold=True)
    text(d, (1754, 2060), "Diferența crește cu 8 la fiecare pas, iar 8 e 24 − 16, diferența sumelor.", 58, TURCOAZ)
    subsol(d, 3508, 2480)
    return img


# --- 3. Cele șase tipare -----------------------------------------------------------------------------

TIPARE = [
    ("1. Același factor", ["9(x + 1) = 7(x + 1)"], "x + 1 = 0", "x = −1", PORTOCALIU),
    ("2. Același produs", ["(x + 7)(x + 9) = (x + 3)(x + 21)"], "7 × 9 și 3 × 21 dau 63", "x = 0", PORTOCALIU),
    ("3. Sus e cât jos", [f("x + 5", "x + 3"), " = ", f("x + 3", "x + 5")], "sus 2x + 8, jos 2x + 8", "2x + 8 = 0, x = −4", TURCOAZ),
    ("4. Același număr sus", [f("1", "x + 3"), " + ", f("1", "x + 7"), " = 0"], "jos: 2x + 10 = 0", "x = −5", TURCOAZ),
    ("5. Patru fracții", [f("1", "x − 7"), " + ", f("1", "x − 9"), " = ", f("1", "x − 6"), " + ", f("1", "x − 10")],
     "jos: 2x − 16 în ambele părți", "2x − 16 = 0, x = 8", ROZ),
    ("6. Cuburile", ["(x − 3)³ + (x − 9)³ = 2(x − 6)³"], "6 e la mijloc între 3 și 9", "x − 6 = 0, x = 6", ROZ),
]


def cele_sase_tipare():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "Când suma e aceeași, e zero", 110, MOV, bold=True)
    text(d, (1754, 265), "Ce e la fel pe ambele părți? Poate fi zero? Îl faci zero. Apoi verifici.", 58, GRI)
    lat, inalt = 1060, 960
    for i, (nume, ec, cheie, x, col) in enumerate(TIPARE):
        x0 = 150 + (i % 3) * (lat + 44)
        y0 = 360 + (i // 3) * (inalt + 40)
        dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), col, None, 10, 36)
        cx = x0 + lat / 2
        text(d, (cx, y0 + 90), nume, 64, col, bold=True)
        px = next(p for p in (80, 72, 64, 56, 52) if latime(ec, p) < lat - 90 or p == 52)
        ecuatie(d, cx, y0 + 330, ec, px, MOV)
        text(d, (cx, y0 + 560), cheie, 50, MOV)
        text(d, (cx, y0 + 740), x, 72, col, bold=True)
    subsol(d, 3508, 2480)
    return img


# --- 4. Fișa copilului -----------------------------------------------------------------------------

def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Ce e la fel?", 110, MOV, bold=True)
    text(d, (160, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 470), "1. Pune în locul lui x numerele de mai jos și calculează.", 56, MOV, ancora="lm")
    cols = [(330, "x"), (930, "(x + 7)(x + 9)"), (1690, "(x + 3)(x + 21)"), (2200, "la fel?")]
    y0 = 560
    for cx, t in cols:
        text(d, (cx, y0 + 60), t, 54, MOV, bold=True)
    linie(d, (160, y0 + 120), (2320, y0 + 120), MOV, 6)
    for i in range(4):
        y = y0 + 120 + 115 + i * 190
        text(d, (330, y), str(i), 64, MOV, bold=True)
        text(d, (930, y), "___ × ___ = _____", 54, GRI)
        text(d, (1690, y), "___ × ___ = _____", 54, GRI)
        text(d, (2200, y), "____", 54, GRI)
        linie(d, (160, y + 95), (2320, y + 95), GRI_DESCHIS, 4)
    y = 1520
    text(d, (160, y), "2. Încercuiește ce e la fel. Scrie x. Pune x înapoi și verifică.", 56, MOV, ancora="lm")
    text(d, (160, y + 85), "Atenție: una dintre ecuații nu are tipar. La ea scrii „fără tipar”.", 50, GRI, ancora="lm")
    ecs = [
        "a)  4(x − 6) = 9(x − 6)",
        "b)  (x + 2)(x + 15) = (x + 5)(x + 6)",
        "c)  7(x − 1) = 2(x − 1)",
        "d)  (x + 3)(x + 8) = (x + 2)(x + 11)",
        "e)  (x + 4)(x + 10) = (x + 5)(x + 8)",
        "f)  3(x − 9) = 5(x − 9)",
    ]
    for i, e in enumerate(ecs):
        yy = y + 250 + i * 225
        text(d, (160, yy), e, 60, MOV, bold=True, ancora="lm")
        text(d, (1580, yy), "x = ______", 56, GRI, ancora="lm")
        linie(d, (160, yy + 100), (2320, yy + 100), GRI_DESCHIS, 4)
    yy = y + 250 + 6 * 225 + 40
    text(d, (160, yy), "Pentru cine știe numere negative:", 50, GRI, ancora="lm")
    text(d, (160, yy + 110), "g)  (x − 3)(x − 8) = (x − 4)(x − 6)", 60, MOV, bold=True, ancora="lm")
    text(d, (1580, yy + 110), "x = ______", 56, GRI, ancora="lm")
    subsol(d, 2480, 3508)
    return img


# --- 5. Cartonașele pentru „Vânătorul de tipare” -------------------------------------------------
# (număr, rândul de sus, rândul de jos, doar pentru cine știe numere negative)

CARTONASE = [
    (1, ["6(x − 5)"], ["= 4(x − 5)"], False),
    (2, ["(x + 2)(x + 7)"], ["= (x + 3)(x + 5)"], False),
    (3, ["(x + 2)(x + 12)"], ["= (x + 3)(x + 8)"], False),
    (4, ["3(x − 8)"], ["= 7(x − 8)"], False),
    (5, ["6(x + 1)"], ["= 4(x + 2)"], False),
    (6, ["(x + 4)(x + 9)"], ["= (x + 3)(x + 12)"], False),
    (7, ["2(x + 4)"], ["= 8(x + 4)"], True),
    (8, ["(x + 4)(x + 5)"], ["= (x + 2)(x + 9)"], False),
    (9, ["8x + 5x"], ["= 6x + 4x"], False),
    (10, ["(x + 5)(x + 8)"], ["= (x + 4)(x + 10)"], False),
    (11, ["9x + 2x"], ["= 6x + 5"], False),
    (12, ["9(x − 2)"], ["= 5(x − 2)"], False),
    (13, ["(x + 3)(x + 9)"], ["= (x + 4)(x + 7)"], False),
    (14, ["(x + 1)(x + 18)"], ["= (x + 2)(x + 9)"], False),
    (15, ["7(x + 6)"], ["= 3(x + 6)"], True),
    (16, ["7(x − 2)"], ["= 5(x − 3)"], False),
    (17, ["(x − 2)(x − 9)"], ["= (x − 3)(x − 6)"], True),
    (18, ["(x + 2)(x + 10)"], ["= (x + 3)(x + 7)"], False),
    (19, ["(x + 6)(x + 7)"], ["= (x + 3)(x + 14)"], False),
    (20, ["(x + 1)(x + 12)"], ["= (x + 3)(x + 5)"], False),
    (21, [f("x + 7", "x + 5")], ["= ", f("x + 5", "x + 7")], False),
    (22, [f("1", "x + 1"), " + ", f("1", "x + 5")], ["= ", f("1", "x + 2"), " + ", f("1", "x + 3")], False),
    (23, [f("1", "x + 2"), " + ", f("1", "x + 8")], ["= 0"], False),
    (24, ["(x − 1)³ + (x − 7)³"], ["= 2(x − 3)³"], False),
    (25, [f("x − 3", "x − 7")], ["= ", f("x + 1", "x + 5")], False),
    (26, [f("1", "x + 2"), " + ", f("1", "x + 6")], ["= 1"], False),
    (27, [f("5", "x − 4"), " + ", f("5", "x − 10")], ["= 0"], False),
    (28, [f("x + 1", "x + 4")], ["= ", f("x + 2", "x + 3")], False),
    (29, [f("1", "x − 3"), " + ", f("1", "x − 5")], ["= ", f("1", "x − 2"), " + ", f("1", "x − 6")], False),
    (30, ["(x − 1)³ + (x − 7)³"], ["= 2(x − 4)³"], False),
]


def cartonase_ecuatii():
    pagini = []
    lat, inalt, marg, spatiu = 1060, 600, 160, 40
    for start in range(0, len(CARTONASE), 10):
        img, d = pagina(A4_PORT)
        for i, (nr, sus, jos, neg) in enumerate(CARTONASE[start:start + 10]):
            x = marg + (i % 2) * (lat + spatiu)
            y = 180 + (i // 2) * (inalt + spatiu)
            dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
            text(d, (x + 50, y + 60), str(nr), 40, GRI, ancora="lm")
            if neg:
                text(d, (x + lat - 50, y + 60), "cu negative", 36, GRI, ancora="rm")
            fractii = any(isinstance(b, tuple) for b in sus + jos)
            px = 84
            un_rand = sus + [" "] + jos
            if fractii and latime(un_rand, px) < lat - 120:
                ecuatie(d, x + lat / 2, y + 320, un_rand, px, MOV)
            else:
                ecuatie(d, x + lat / 2, y + (230 if fractii else 250), sus, px, MOV)
                ecuatie(d, x + lat / 2, y + (450 if fractii else 400), jos, px, MOV)
        titlu = "Vânătorul de tipare · ora 2" if start >= 20 else "Vânătorul de tipare · ora 1"
        text(d, (1240, 100), titlu, 44, GRI)
        text(d, (1240, 3440), "Se decupează pe liniile gri. Numărul din colț e pentru lista de răspunsuri din ghid.", 36, GRI)
        pagini.append(img)
    return pagini


if __name__ == "__main__":
    n = "5.05 - "
    salveaza([cutiile()], IESIRE / (n + "1 Noua cutii cat sapte cutii"))
    salveaza([incercam_numere()], IESIRE / (n + "2 Incercam numere"))
    salveaza([cele_sase_tipare()], IESIRE / (n + "3 Cele sase tipare"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, ce e la fel"))
    salveaza(cartonase_ecuatii(), IESIRE / (n + "5 Cartonase pentru Vanatorul de tipare"), png=False)
    for fis in sorted(IESIRE.iterdir()):
        print(fis.name, fis.stat().st_size // 1024, "KB")
