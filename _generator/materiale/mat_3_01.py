"""Materialele de printat pentru ghidul 3.01 - Împart la 5 prin dublare (Împărțirea la 10, 100, 5, 25, 50).

Rulare, din `_generator/`: ``PYTHONDONTWRITEBYTECODE=1 python -X utf8 materiale/mat_3_01.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.01 - Impart la 5 prin dublare/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, ROZ, S, TURCOAZ,
                   abac, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.01 - Impart la 5 prin dublare" / "Materiale")

# Mișcările pentru fiecare împărțitor, pe rând.
MISCARI = {
    5: ["dublu", "o tijă la dreapta"],
    50: ["dublu", "două tije la dreapta"],
    25: ["dublu", "dublu", "două tije la dreapta"],
}


def lant(a, m):
    """Numerele din lanț, pas cu pas: 675 ÷ 25 → [1350, 2700, 27]. Doar pentru împărțiri exacte."""
    pasi, x = [], a
    for mis in MISCARI[m]:
        if mis == "dublu":
            x = x * 2
        elif mis == "o tijă la dreapta":
            assert x % 10 == 0, (a, m, x)
            x = x // 10
        else:
            assert x % 100 == 0, (a, m, x)
            x = x // 100
        pasi.append(x)
    assert pasi[-1] * m == a, (a, m)
    return pasi


def cu_rest(a, m):
    """73 ÷ 5 → (146, 14, 6, 3): numărul dublat, câtul, ce cade la mutare, restul."""
    x = a * (4 if m == 25 else 2)
    tije = 1 if m == 5 else 2
    cat, cade = divmod(x, 10 ** tije)
    rest = cade // (4 if m == 25 else 2)
    assert (cat, rest) == divmod(a, m), (a, m)
    return x, cat, cade, rest


def latime(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def sageata(d, x1, x2, y, col=GRI, grosime=10):
    linie(d, (x1, y), (x2 - 40, y), col, grosime)
    d.polygon([((x2 - 50) * S, (y - 30) * S), (x2 * S, y * S), ((x2 - 50) * S, (y + 30) * S)], fill=col)


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "230 ÷ 5 = 46", 120, MOV, bold=True)
    text(d, (1754, 300), "Dublez, apoi mut numărul o tijă la dreapta", 64, GRI)
    abac(d, 300, 420, (4, 6, 0), "230 dublat = 460")
    abac(d, 2130, 420, (0, 4, 6), "230 ÷ 5 = 46", goala=0)
    sageata(d, 1440, 2080, 1020, ROZ, 18)
    text(d, (1760, 900), "÷ 10", 96, ROZ, bold=True)
    text(d, (1760, 1140), "o tijă la dreapta", 52, ROZ)
    text(d, (1754, 2220), "Zeroul cade: aceleași bile, o tijă mai la dreapta.", 64, TURCOAZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def plansa():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Împart la 5 prin dublare", 120, MOV, bold=True)
    text(d, (1754, 300), "Trei împărțiri, două mișcări: dublez și mut pe tije", 64, GRI)
    randuri = [(5, 235), (50, 1350), (25, 675)]
    x_la, x_ce, x_ex = 220, 700, 1720
    text(d, (x_la, 450), "Împart la", 52, GRI, ancora="lm")
    text(d, (x_ce, 450), "Ce faci", 52, GRI, ancora="lm")
    text(d, (x_ex, 450), "De exemplu", 52, GRI, ancora="lm")
    y = 650
    for m, a in randuri:
        col = TURCOAZ if m == 5 else ROZ
        text(d, (x_la, y), f"÷ {m}", 130, col, bold=True, ancora="lm")
        mis = MISCARI[m]
        text(d, (x_ce, y - 45), ", ".join(mis[:-1]) + ",", 64, MOV, ancora="lm")
        text(d, (x_ce, y + 45), mis[-1], 64, MOV, ancora="lm")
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
    # rândul cu rest, despărțit de celelalte
    linie(d, (220, y - 190), (3290, y - 190), GRI_DESCHIS, 6)
    x2, cat, cade, rest = cu_rest(73, 5)
    text(d, (x_la, y - 10), "Cu rest", 80, MOV, bold=True, ancora="lm")
    text(d, (x_ce, y - 45), "ce cade la mutare", 64, MOV, ancora="lm")
    text(d, (x_ce, y + 45), "e dublul restului", 64, MOV, ancora="lm")
    x = x_ex
    bucati = [("73", MOV), (str(x2), MOV), (f"{cat} rest {rest}", ROZ)]
    for i, (t, col) in enumerate(bucati):
        text(d, (x, y), t, 100, col, bold=True, ancora="lm")
        x += latime(t, 100)
        if i < len(bucati) - 1:
            sageata(d, x + 30, x + 170, y, GRI, 8)
            x += 210
    text(d, (x_ex, y + 110), f"câtul {cat}; {cade} e dublul lui {rest}", 52, GRI, ancora="lm")
    text(d, (x_ex, y + 175), "la ÷ 25, ce cade se înjumătățește de două ori", 52, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


# Fișa copilului: primul rând e modelul, completat.
FISA = [(235, 5), (315, 5), (1450, 50), (475, 25), (380, 5), (2350, 50), (825, 25), (465, 5), (3150, 50), (1175, 25)]


def rand_fisa(d, y, a, m, model=False):
    text(d, (160, y), f"{a} ÷ {m}", 86, MOV, bold=True, ancora="lm")
    pasi = lant(a, m)
    lat, inalt, pas = 420, 150, 560
    x = 760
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
    text(d, (1240, 180), "Împart la 5 prin dublare", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 440), "1. Spune cu voce tare ce faci, apoi scrie fiecare număr în căsuța lui.", 46, MOV, ancora="lm")
    text(d, (160, 510), "2. Căsuța cu marginea groasă e rezultatul.", 46, MOV, ancora="lm")
    text(d, (160, 580), "3. Verifică: rezultatul înmulțit cu 5, 50 sau 25 dă numărul de la început?", 46, MOV, ancora="lm")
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


# Cartonașele pentru jocul „Bancomatul”: (suma, împărțitorul, cu rest?)
CERERI = [
    (235, 5), (165, 5), (380, 5), (415, 5), (290, 5), (145, 5), (470, 5), (325, 5),
    (1350, 50), (850, 50), (2450, 50), (1150, 50),
    (675, 25), (475, 25), (1125, 25), (825, 25), (1875, 25), (350, 25),
    (237, 5), (168, 5), (1370, 50), (890, 50), (690, 25), (480, 25),
]


def ce_cere(m):
    return "în plicuri de 25 de lei" if m == 25 else f"în bancnote de {m} lei"


def cartonase_bancomat():
    pagini = []
    lat, inalt, marg, spatiu = 700, 760, 140, 40
    for start in range(0, len(CERERI), 12):
        img, d = pagina(A4_PORT)
        for i, (suma, m) in enumerate(CERERI[start:start + 12]):
            x = marg + (i % 3) * (lat + spatiu)
            y = 150 + (i // 3) * (inalt + spatiu)
            rest = suma % m != 0
            col = ROZ if m == 25 else (TURCOAZ if m == 50 else MOV)
            dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
            if rest:
                dreptunghi(d, (x + 40, y + 40), (x + 300, y + 130), MOV, None, 5, 30)
                text(d, (x + 170, y + 85), "cu rest", 44, MOV, bold=True)
            text(d, (x + lat / 2, y + 290), f"{suma}", 190, col, bold=True)
            text(d, (x + lat / 2, y + 450), "lei", 80, col, bold=True)
            text(d, (x + lat / 2, y + 585), ce_cere(m), 54, MOV, bold=True)
            if rest:
                text(d, (x + lat / 2, y + 670), "Câți lei rămân?", 46, GRI)
        text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
        pagini.append(img)
    return pagini


if __name__ == "__main__":
    for a, m in FISA:
        print(f"{a} ÷ {m}:", " → ".join(str(p) for p in lant(a, m)))
    for suma, m in CERERI:
        c, r = divmod(suma, m)
        print(f"{suma} lei ÷ {m}: {c}" + (f" rest {r}" if r else ""))
    print("73 ÷ 5:", cu_rest(73, 5))
    n = "3.01 - "
    salveaza([pe_abac()], IESIRE / (n + "1 Pe abac, 230 impartit la 5"))
    salveaza([plansa()], IESIRE / (n + "2 Plansa, impart la 5 prin dublare"))
    salveaza([fisa_copilului()], IESIRE / (n + "3 Fisa copilului, impart prin dublare"))
    salveaza(cartonase_bancomat(), IESIRE / (n + "4 Cartonase pentru jocul Bancomatul"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
