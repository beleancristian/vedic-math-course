"""Materialele de printat pentru ghidul 4.01 - Numerele cu bară.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_01.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.01 - Numerele cu bara/Materiale/`.

O cifră cu bară se desenează ca cifră cu o linie deasupra (nu ne bazăm pe caracterele Unicode combinate).
Numerele cu bară se dau ca liste de cifre: negativ = cu bară. [3, -2] e 3 2̄, adică 28.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.01 - Numerele cu bara" / "Materiale")


# ---------- unelte pentru cifrele cu bară ----------

def valoare(cifre):
    """Valoarea pe locuri: [5, -6, -5] -> 500 - 60 - 5 = 435."""
    v = 0
    for c in cifre:
        v = v * 10 + c
    return v


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def pas(px):
    """Distanța dintre două cifre ale aceluiași număr (cifrele stau puțin depărtate, ca bara să se vadă pe una singură)."""
    return px * 0.78


def lat_numar(cifre, px):
    return pas(px) * (len(cifre) - 1) + lat_text("8", px)


def numar(d, x, y, cifre, px, col=MOV, bold=True, ancora="m", col_bara=None):
    """Desenează un număr cu bare. x e mijlocul (ancora "m"), marginea stângă ("l") sau dreaptă ("r"); y e mijlocul."""
    w = lat_numar(cifre, px)
    x0 = {"m": x - w / 2, "l": x, "r": x - w}[ancora] + lat_text("8", px) / 2
    for i, c in enumerate(cifre):
        xc = x0 + i * pas(px)
        culoare = col[i] if isinstance(col, (list, tuple)) else col
        text(d, (xc, y), str(abs(c)), px, culoare, bold=bold)
        if c < 0:
            wc = lat_text(str(abs(c)), px, bold)
            yb = y - px * 0.56
            linie(d, (xc - wc / 2 - px * 0.06, yb), (xc + wc / 2 + px * 0.06, yb), col_bara or culoare, max(5, px * 0.075))
    return w


def rand(d, x, y, parti, px, ancora="l"):
    """Un rând amestecat: parti = listă de (conținut, culoare, bold); conținutul e text sau listă de cifre cu bară."""
    spatiu = lat_text(" ", px)
    latimi = []
    for cont, _, b in parti:
        latimi.append(lat_numar(cont, px) if isinstance(cont, list) else lat_text(cont, px, b))
    total = sum(latimi) + spatiu * (len(parti) - 1)
    xc = {"l": x, "m": x - total / 2, "r": x - total}[ancora]
    for (cont, col, b), w in zip(parti, latimi):
        if isinstance(cont, list):
            numar(d, xc, y, cont, px, col, b, ancora="l")
        else:
            text(d, (xc, y), cont, px, col, bold=b, ancora="lm")
        xc += w + spatiu
    return total


def sageata(d, x1, x2, y, col=GRI, gros=8):
    linie(d, (x1, y), (x2 - 40, y), col, gros)
    d.polygon([((x2 - 50) * S, (y - 30) * S), (x2 * S, y * S), ((x2 - 50) * S, (y + 30) * S)], fill=col)


def coloane(a, b):
    """Scăderea pe coloane, fără împrumut: diferența pe fiecare coloană."""
    return [int(x) - int(y) for x, y in zip(str(a), str(b))]


# ---------- 1. Ce înseamnă bara ----------

def ce_inseamna_bara():
    img, d = pagina(A4_LAT)
    text(d, (1754, 180), "Cifra cu bară se scade", 120, MOV, bold=True)
    text(d, (1754, 310), "Bara stă doar pe cifra de sub ea", 64, GRI)
    # stânga: 3 2̄ mare
    dreptunghi(d, (220, 470), (1560, 1900), GRI_DESCHIS, None, 8, 40)
    numar(d, 890, 880, [3, -2], 380, [MOV, ROZ])
    text(d, (890, 1260), "3 zeci, minus 2", 72, GRI)
    text(d, (890, 1440), "30 − 2 = 28", 120, ROZ, bold=True)
    text(d, (890, 1640), "Pe scurt: 3 scade la 2,", 56, GRI)
    text(d, (890, 1730), "perechea lui 2 e 8", 56, GRI)
    # dreapta: alte exemple
    x, y = 1800, 640
    for cif, rez in (([7, -3], "= 70 − 3 = 67"), ([4, -1], "= 40 − 1 = 39"), ([9, -4], "= 90 − 4 = 86")):
        rand(d, x, y, [(cif, MOV, True), (rez, MOV, False)], 110)
        y += 240
    # abacul
    dreptunghi(d, (1740, 1420), (3300, 1900), TURCOAZ, None, 8, 40)
    text(d, (2520, 1520), "Pe abac, plus 9:", 64, TURCOAZ, bold=True)
    text(d, (2520, 1620), "pun o zece și scot unu", 64, TURCOAZ)
    rand(d, 2520, 1780, [("+9 = +10 − 1, scris", TURCOAZ, False), ([1, -1], TURCOAZ, True)], 72, ancora="m")
    # atenția
    rand(d, 1754, 2150, [("Atenție:", ROZ, True), ([-3, -2], ROZ, True), ("înseamnă −32, nu 28.", ROZ, False)], 72, ancora="m")
    subsol(d, 3508, 2480)
    return img


# ---------- 2. Scăderea fără împrumut ----------

def scaderea_fara_imprumut():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "623 − 188, fără împrumut", 120, MOV, bold=True)
    text(d, (1754, 300), "Scazi fiecare coloană, de la stânga. Ce lipsește scrii cu bară.", 64, GRI)
    px, cw = 190, 250
    xs = [640 + i * cw for i in range(3)]
    y1, y2 = 700, 950
    for x, c in zip(xs, "623"):
        text(d, (x, y1), c, px, MOV, bold=True)
    text(d, (xs[0] - 260, y2), "−", px, MOV, bold=True)
    for x, c in zip(xs, "188"):
        text(d, (x, y2), c, px, MOV, bold=True)
    linie(d, (xs[0] - 330, 1110), (xs[-1] + 150, 1110), MOV, 12)
    y3 = 1270
    rezultat = coloane(623, 188)
    culori = [MOV, ROZ, ROZ]
    for x, c, col in zip(xs, rezultat, culori):
        numar(d, x, y3, [c], px, col)
    for x, t, col in zip(xs, ("6 − 1", "2 − 8", "3 − 8"), culori):
        text(d, (x, y3 + 200), t, 52, col)
    for x, t, col in zip(xs, ("5", "iese −6", "iese −5"), culori):
        text(d, (x, y3 + 280), t, 52, GRI)
    # dreapta: citirea
    x = 1760
    rand(d, x, 700, [([5, -6, -5], MOV, True), ("înseamnă 500 − 65", MOV, False)], 96)
    text(d, (x, 900), "Citești cu Toate din 9 și ultimul din 10:", 60, GRI, ancora="lm")
    text(d, (x, 1030), "5 scade la 4", 84, MOV, bold=True, ancora="lm")
    text(d, (x, 1160), "6 din 9 dă 3", 84, ROZ, bold=True, ancora="lm")
    text(d, (x, 1290), "5 din 10 dă 5", 84, ROZ, bold=True, ancora="lm")
    text(d, (x, 1480), "623 − 188 = 435", 120, MOV, bold=True, ancora="lm")
    text(d, (1754, 2020), "Verificare: 435 + 188 = 623", 72, TURCOAZ, bold=True)
    text(d, (1754, 2150), "Pe abac ai împrumutat de două ori. Aici împrumuți o singură dată, la sfârșit.", 56, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------- 3. Citirea pe bucăți ----------

def pe_bucati():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Citirea pe bucăți", 120, MOV, bold=True)
    text(d, (1754, 300), "Tai imediat după ultima cifră cu bară din fiecare grup. Citești fiecare bucată, apoi le lipești.", 54, GRI)
    exemple = [
        ([[3, -6], [2]], ["24", "2"], "242"),
        ([[1, -2], [4]], ["08", "4"], "84"),
        ([[5, -2, -3], [1]], ["477", "1"], "4771"),
        ([[4, -2], [3, -1]], ["38", "29"], "3829"),
    ]
    px = 130
    y = 580
    for bucati, valori, rez in exemple:
        # numărul întreg, cu tăieturile roz
        x = 300
        xs_mij = []
        for j, b in enumerate(bucati):
            w = lat_numar(b, px)
            numar(d, x, y, b, px, MOV, ancora="l")
            xs_mij.append(x + w / 2)
            x += w
            if j < len(bucati) - 1:
                linie(d, (x + 45, y - 110), (x + 45, y + 90), ROZ, 10)
                x += 90
            else:
                x_final = x
        # săgeata și bucățile citite
        sageata(d, 1150, 1380, y)
        rand(d, 1460, y, [(valori[0], TURCOAZ, True), ("|", ROZ, True), (valori[1], TURCOAZ, True)], px)
        sageata(d, 2250, 2480, y)
        text(d, (2560, y), rez, px, MOV, bold=True, ancora="lm")
        y += 400
    text(d, (1754, 2200), "Zeroul din față nu se scrie: 08 și 4 fac 84.", 60, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------- 4. Fără cifre mari ----------

def fara_cifre_mari():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Fără cifre mari", 120, MOV, bold=True)
    text(d, (1754, 300), "Cifrele mari sunt 6, 7, 8, 9. Le schimbăm cu cifre mici, cu bară.", 64, GRI)
    text(d, (1754, 460), "Cifra din fața cifrelor mari crește cu 1. Cifrele mari: toate din 9 și ultima din 10.", 56, MOV)
    exemple = [
        ("287", [3, -1, -3], "300 − 13 = 287"),
        ("38", [4, -2], "40 − 2 = 38"),
        ("3888", [4, -1, -1, -2], "4000 − 112 = 3888"),
        ("2894", [3, -1, -1, 4], "3000 − 110 + 4 = 2894"),
    ]
    y = 720
    for nr, cif, verif in exemple:
        text(d, (700, y), nr, 140, MOV, bold=True, ancora="rm")
        sageata(d, 800, 1020, y)
        numar(d, 1100, y, cif, 140, ROZ, ancora="l")
        text(d, (2000, y), verif, 72, TURCOAZ, ancora="lm")
        y += 370
    text(d, (1754, 2200), "Verifici: numărul fără bare, minus cifrele cu bară, pe locul lor.", 60, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------- 5. Fișa copilului ----------

def casuta(d, x, y, w=260, h=150):
    dreptunghi(d, (x, y - h / 2), (x + w, y + h / 2), GRI, None, 5, 20)


def scadere_coloana(d, x, y, a, b, px=100):
    """O scădere așezată pe coloane, cu rând gol pentru rezultatul cu bare și «adică ___»."""
    cw = 110
    sa, sb = str(a), str(b)
    for i, c in enumerate(sa):
        text(d, (x + i * cw, y), c, px, MOV, bold=True)
    text(d, (x - 110, y + 150), "−", px, MOV, bold=True)
    for i, c in enumerate(sb):
        text(d, (x + i * cw, y + 150), c, px, MOV, bold=True)
    linie(d, (x - 150, y + 240), (x + (len(sa) - 1) * cw + 70, y + 240), MOV, 8)
    text(d, (x - 150, y + 480), "adică ________", 52, MOV, ancora="lm")


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Numerele cu bară", 110, MOV, bold=True)
    text(d, (160, 330), "Numele: ______________________", 56, MOV, ancora="lm")
    # 1
    text(d, (160, 470), "1. Ce număr e?", 60, MOV, bold=True, ancora="lm")
    for i, cif in enumerate(([3, -2], [7, -3], [5, -1], [9, -4])):
        x = 200 + i * 560
        numar(d, x, 640, cif, 100, MOV, ancora="l")
        text(d, (x + 190, 640), "=", 80, GRI)
        casuta(d, x + 240, 640, 220, 140)
    # 2
    text(d, (160, 850), "2. Scrie cu bară:", 60, MOV, bold=True, ancora="lm")
    for i, n in enumerate((39, 57, 78, 18)):
        x = 200 + i * 560
        text(d, (x, 1020), str(n), 100, MOV, bold=True, ancora="lm")
        text(d, (x + 190, 1020), "=", 80, GRI)
        casuta(d, x + 240, 1020, 220, 140)
    # 3
    text(d, (160, 1230), "3. Scade pe coloane, fără împrumut. Apoi citește rezultatul.", 56, MOV, bold=True, ancora="lm")
    for i, (a, b) in enumerate(((742, 386), (915, 478), (834, 572), (6000, 3458))):
        scadere_coloana(d, 270 + i * 550, 1400, a, b)
    # 4
    text(d, (160, 2060), "4. Ai nevoie de bare? Încercuiește DA sau NU, apoi calculează.", 56, MOV, bold=True, ancora="lm")
    for i, t in enumerate(("5432 − 1211", "903 − 457", "768 − 345")):
        x = 220 + i * 760
        text(d, (x, 2210), t, 72, MOV, bold=True, ancora="lm")
        text(d, (x, 2330), "DA   NU", 56, GRI, bold=True, ancora="lm")
        text(d, (x, 2450), "= ________", 56, MOV, ancora="lm")
    # 5
    text(d, (160, 2680), "5. Dacă ai terminat: scrie fără cifre mari (6, 7, 8, 9).", 56, MOV, bold=True, ancora="lm")
    for i, n in enumerate((378, 289, 173, 4692)):
        x = 200 + i * 560
        text(d, (x, 2860), str(n), 90, MOV, bold=True, ancora="lm")
        text(d, (x, 3000), "= ________", 56, MOV, ancora="lm")
    text(d, (1240, 3230), "Verifici: rezultatul plus numărul scăzut trebuie să dea numărul de sus.", 44, GRI)
    subsol(d, 2480, 3508)
    return img


# ---------- 6. Cartonașe pentru Termometrul ----------

USOR = [[2, -4], [2, -1], [3, -5], [3, -4], [3, -2], [4, -5], [4, -3], [4, -1], [5, -4], [5, -2],
        [6, -5], [6, -3], [6, -1], [7, -5], [7, -2], [8, -4], [8, -3], [8, -1], [1, -1, -5], [9, -3]]
GREU = [(312, 297), (502, 484), (423, 399), (716, 688), (724, 691), (510, 473), (413, 374), (209, 168),
        (925, 878), (743, 688), (211, 155), (540, 482), (617, 555), (853, 789), (346, 274), (563, 487),
        (806, 728), (631, 548), (910, 821), (382, 291)]


def pagina_cartonase(continuturi, desen_cartonas, eticheta):
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 530, 610, 120, 40
    for i, c in enumerate(continuturi):
        x = marg + (i % 4) * (lat + spatiu)
        y = 180 + (i // 4) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        desen_cartonas(d, x + lat / 2, y + inalt / 2 + 20, c)
        text(d, (x + 50, y + 60), eticheta, 36, GRI, ancora="lm")
    text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
    return img


def cartonase_termometru():
    def usor(d, x, y, cif):
        numar(d, x, y, cif, 230 if len(cif) == 2 else 180, MOV)

    def greu(d, x, y, ab):
        a, b = ab
        text(d, (x, y - 90), str(a), 130, ROZ, bold=True)
        text(d, (x, y + 70), "− " + str(b), 130, ROZ, bold=True)

    return [pagina_cartonase(USOR, usor, "Termometrul"),
            pagina_cartonase(GREU, greu, "Termometrul, greu")]


def verifica_datele():
    """Verificări de mână, puse în cod: tot ce e pe materiale trebuie să iasă."""
    assert valoare([3, -2]) == 28 and valoare([5, -6, -5]) == 435 and coloane(623, 188) == [5, -6, -5]
    assert valoare([3, -6, 2]) == 242 and valoare([1, -2, 4]) == 84
    assert valoare([5, -2, -3, 1]) == 4771 and valoare([4, -2, 3, -1]) == 3829
    assert valoare([3, -1, -3]) == 287 and valoare([4, -2]) == 38
    assert valoare([4, -1, -1, -2]) == 3888 and valoare([3, -1, -1, 4]) == 2894
    usor = [valoare(c) for c in USOR]
    assert len(set(usor)) == 20 and all(10 < v < 100 for v in usor)
    greu = []
    for a, b in GREU:
        col = coloane(a, b)
        assert valoare(col) == a - b and any(c < 0 for c in col) and col[0] == 1 and b % 10
        greu.append(a - b)
    assert len(set(greu)) == 20 and all(10 < v < 100 for v in greu)
    return usor, greu


if __name__ == "__main__":
    usor, greu = verifica_datele()
    n = "4.01 - "
    salveaza([ce_inseamna_bara()], IESIRE / (n + "1 Cifra cu bara se scade"))
    salveaza([scaderea_fara_imprumut()], IESIRE / (n + "2 Scaderea fara imprumut, 623 minus 188"))
    salveaza([pe_bucati()], IESIRE / (n + "3 Citirea pe bucati"))
    salveaza([fara_cifre_mari()], IESIRE / (n + "4 Fara cifre mari"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului"))
    pagini = cartonase_termometru()
    salveaza(pagini, IESIRE / (n + "6 Cartonase pentru jocul Termometrul"), png=False)
    # PNG de control pentru cartonașe, în scratchpad (nu în Materiale)
    ctrl = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if ctrl:
        salveaza(pagini[:1], ctrl / "carton_usor")
        salveaza(pagini[1:], ctrl / "carton_greu")
    print("usor:", sorted(usor))
    print("greu:", [(f"{a} − {b}", a - b, coloane(a, b)) for a, b in sorted(GREU, key=lambda p: p[0] - p[1])])
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
