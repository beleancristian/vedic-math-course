"""Materialele de printat pentru ghidul 2.14 - Înmulțirea țăranilor (înmulțirea țărănească rusească).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_14.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.14 - Inmultirea taranilor/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 2" / "2.14 - Inmultirea taranilor" / "Materiale"


def tabel(a, b):
    """Rândurile tabelului țăranului: stânga se înjumătățește fără rest, dreapta se dublează, până la 1."""
    randuri = [(a, b)]
    while a > 1:
        a, b = a // 2, b * 2
        randuri.append((a, b))
    return randuri


def pastrate(a, b):
    return [d for s, d in tabel(a, b) if s % 2 == 1]


def verifica(a, b):
    p = pastrate(a, b)
    assert sum(p) == a * b, (a, b)
    return p


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


# ---------------------------------------------------------------- 1. tabelul pe 13 × 24

def tabelul_taranului():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "13 × 24 cu tabelul țăranului", 120, MOV, bold=True)
    text(d, (1754, 300), "Stânga: jumătate, fără rest. Dreapta: dublul.", 64, GRI)
    xs, xd, sep = 560, 1120, 840
    text(d, (xs, 470), "stânga", 56, GRI)
    text(d, (xd, 470), "dreapta", 56, GRI)
    linie(d, (sep, 430), (sep, 1420), GRI, 8)
    y = 640
    for s, dr in tabel(13, 24):
        par = s % 2 == 0
        text(d, (xs, y), str(s), 160, GRI if par else MOV, bold=True)
        text(d, (xd, y), str(dr), 160, GRI if par else TURCOAZ, bold=True)
        if par:
            linie(d, (340, y), (1380, y), ROZ, 16)
            text(d, (1470, y), "par: se taie", 60, ROZ, bold=True, ancora="lm")
        else:
            text(d, (1470, y), "impar: rămâne", 60, TURCOAZ, bold=True, ancora="lm")
        y += 220
    linie(d, (300, 1500), (1900, 1500), MOV, 10)
    text(d, (1100, 1650), "24 + 96 + 192 = 312", 130, MOV, bold=True)
    text(d, (1100, 1850), "Pe abac: 13 × 24 = 312", 72, GRI)
    x, y = 2150, 560
    for mic, mare, col in [
        ("1. Stânga: jumătate, fără rest", "13 → 6 → 3 → 1", MOV),
        ("2. Dreapta: dublul", "24 → 48 → 96 → 192", TURCOAZ),
        ("3. Te oprești când în stânga e 1", "", MOV),
        ("4. Tai rândurile cu stânga pară", "6 e par: se taie", ROZ),
        ("5. Aduni ce rămâne în dreapta", "312", MOV),
    ]:
        text(d, (x, y), mic, 58, GRI, ancora="lm")
        if mare:
            text(d, (x, y + 105), mare, 90, col, bold=True, ancora="lm")
            y += 300
        else:
            y += 150
    text(d, (1754, 2230), "Impar rămâne, par se taie.", 80, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 2. coșurile țăranului

def cos(d, x, y, n, col=MOV, px=48):
    """Un coș: corpul (trapez) cu toarta deasupra și numărul de ouă în el. (x, y) e mijlocul de jos."""
    w, h = 118, 100
    pts = [(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 16, y), (x - w / 2 + 16, y)]
    d.polygon([(a * S, b * S) for a, b in pts], fill=ALB, outline=col, width=6 * S)
    d.arc([(x - 42) * S, (y - h - 60) * S, (x + 42) * S, (y - h + 60) * S], 180, 360, fill=col, width=6 * S)
    text(d, (x, y - h / 2 + 2), str(n), px, col, bold=True)


def rand_de_cosuri(d, x0, y, cate, oua, stinga_eticheta):
    """Coșurile puse câte două; cel fără pereche e roz. Întoarce x-ul de după ultimul coș."""
    w, in_pereche, intre = 118, 12, 56
    x = x0 + w / 2
    for i in range(cate):
        singur = cate % 2 == 1 and i == cate - 1
        cos(d, x, y, oua, ROZ if singur else MOV, 44 if oua >= 100 else 48)
        x += w + (in_pereche if i % 2 == 0 else intre)
    text(d, (120, y - 90), stinga_eticheta[0], 64, MOV, bold=True, ancora="lm")
    text(d, (120, y - 10), stinga_eticheta[1], 48, GRI, ancora="lm")
    return x


def cosurile_taranului():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Coșurile țăranului: 13 × 24", 120, MOV, bold=True)
    text(d, (1754, 290), "Varsă ouăle din două coșuri într-unul. Coșul fără pereche îl pune deoparte.", 58, GRI)
    x_dep = 3080
    dreptunghi(d, (2840, 380), (3340, 1990), GRI, None, 5, 30)
    text(d, (x_dep, 450), "deoparte", 58, ROZ, bold=True)
    randuri = [(13, 24), (6, 48), (3, 96), (1, 192)]
    y = 720
    for cate, oua in randuri:
        eticheta = (f"{cate} coșuri", f"câte {oua} de ouă") if cate > 1 else ("1 coș", f"cu {oua} de ouă")
        rand_de_cosuri(d, 620, y, cate, oua, eticheta)
        if cate % 2 == 1:
            cos(d, x_dep, y, oua, ROZ, 44 if oua >= 100 else 48)
        else:
            text(d, (x_dep, y - 50), "nimic", 56, GRI)
        y += 400
    text(d, (1754, 2150), "Deoparte: 24 + 96 + 192 = 312 de ouă", 96, MOV, bold=True)
    text(d, (1754, 2290), "Un coș rămâne fără pereche doar când numărul de coșuri e impar.", 54, ROZ)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 3. fișa copilului

FISA = [(5, 23), (7, 17), (6, 25), (11, 26), (19, 21), (22, 36)]


def celula(d, x0, y0, a, b, model=False):
    lat, inalt = 1060, 830
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    text(d, (x0 + 50, y0 + 75), f"{a} × {b}", 76, MOV, bold=True, ancora="lm")
    xs, xd, sep = x0 + 320, x0 + 680, x0 + 500
    text(d, (xs, y0 + 160), "stânga", 40, GRI)
    text(d, (xd, y0 + 160), "dreapta", 40, GRI)
    linie(d, (sep, y0 + 130), (sep, y0 + 700), GRI, 5)
    randuri = tabel(a, b)
    for i in range(5):
        yy = y0 + 250 + i * 95
        dreptunghi(d, (xs - 110, yy - 38), (xs + 110, yy + 38), GRI, None, 3, 14)
        dreptunghi(d, (xd - 150, yy - 38), (xd + 150, yy + 38), GRI, None, 3, 14)
        if i < len(randuri) and (i == 0 or model):
            s, dr = randuri[i]
            text(d, (xs, yy), str(s), 60, MOV, bold=True)
            text(d, (xd, yy), str(dr), 60, MOV, bold=True)
            if model and s % 2 == 0:
                linie(d, (xs - 150, yy), (xd + 190, yy), ROZ, 8)
    yb = y0 + 755
    text(d, (x0 + 50, yb), "Aduni:", 44, MOV, ancora="lm")
    dreptunghi(d, (x0 + 200, yb - 42), (x0 + 480, yb + 42), GRI, None, 4, 14)
    text(d, (x0 + 540, yb), "Pe abac:", 44, MOV, ancora="lm")
    dreptunghi(d, (x0 + 740, yb - 42), (x0 + 1020, yb + 42), GRI, None, 4, 14)
    if model:
        rez = str(a * b)
        text(d, (x0 + 340, yb), rez, 60, MOV, bold=True)
        text(d, (x0 + 880, yb), rez, 60, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Tabelul țăranului", 110, MOV, bold=True)
    text(d, (140, 320), "Numele: ______________________", 60, MOV, ancora="lm")
    for i, t in enumerate([
        "1. Stânga: jumătate, fără rest. Dreapta: dublul. Te oprești când în stânga e 1.",
        "2. Tai cu o linie rândurile unde numărul din stânga e par.",
        "3. Aduni numerele rămase în dreapta. Nu se umplu mereu toate rândurile.",
        "4. Faci aceeași înmulțire pe abac. Trebuie să iasă la fel.",
    ]):
        text(d, (140, 440 + i * 68), t, 44, MOV, ancora="lm")
    for i, (a, b) in enumerate(FISA):
        x0 = 140 + (i % 2) * 1140
        y0 = 800 + (i // 2) * 880
        celula(d, x0, y0, a, b, model=(i == 0))
    subsol(d, 2480, 3508)
    return img


# ---------------------------------------------------------------- 4. cartonașele pentru joc

CARTONASE = [(19, 23), (21, 14), (25, 12), (27, 15), (29, 13),
             (23, 17), (26, 21), (22, 18), (28, 11), (31, 12)]


def cartonase_joc():
    img, d = pagina(A4_PORT)
    lat, inalt = 1060, 580
    for i, (a, b) in enumerate(CARTONASE):
        x = 140 + (i % 2) * (lat + 80)
        y = 200 + (i // 2) * (inalt + 60)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        cx = x + lat / 2
        text(d, (cx - 230, y + 110), "stânga", 44, GRI)
        text(d, (cx + 230, y + 110), "dreapta", 44, GRI)
        linie(d, (cx, y + 90), (cx, y + 420), GRI, 6)
        text(d, (cx - 230, y + 290), str(a), 190, MOV, bold=True)
        text(d, (cx + 230, y + 290), str(b), 190, ROZ, bold=True)
        text(d, (cx, y + 500), "Țăranii la târg", 40, GRI)
    text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
    return img


if __name__ == "__main__":
    verifica(13, 24)
    for a, b in FISA + CARTONASE:
        p = verifica(a, b)
        print(f"{a} × {b} = {a * b}  ({' + '.join(map(str, p))}), rânduri: {len(tabel(a, b))}")
    for a, b in CARTONASE:
        assert len(tabel(a, b)) == 5, (a, b)  # cinci copii, cinci rânduri
    for a, b in FISA:
        assert len(tabel(a, b)) <= 5, (a, b)  # încape în cele cinci rânduri ale căsuței
    n = "2.14 - "
    salveaza([tabelul_taranului()], IESIRE / (n + "1 Tabelul taranului, 13 ori 24"))
    salveaza([cosurile_taranului()], IESIRE / (n + "2 Cosurile taranului"))
    salveaza([fisa_copilului()], IESIRE / (n + "3 Fisa copilului, tabelul taranului"))
    salveaza([cartonase_joc()], IESIRE / (n + "4 Cartonase pentru jocul Taranii la targ"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
