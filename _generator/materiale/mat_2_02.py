"""Materialele de printat pentru ghidul 2.02 - Sandvișul lui 11 (Înmulțirea cu 11 și cu 111, 22, 33).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_02.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.02 - Sandvisul lui 11/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   abac, cartonase, dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 2"
          / "2.02 - Sandvisul lui 11" / "Materiale")
PAINE = "#FDEBD0"      # feliile, portocaliu foarte deschis
UMPLUTURA = "#FCDDE8"  # umplutura, roz foarte deschis


def sageata(d, a, b, col, grosime=12, varf=50):
    linie(d, a, b, col, grosime)
    ung = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - varf * math.cos(ung - 0.45), b[1] - varf * math.sin(ung - 0.45))
    p2 = (b[0] - varf * math.cos(ung + 0.45), b[1] - varf * math.sin(ung + 0.45))
    d.polygon([(b[0] * S, b[1] * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=col)


def felie(d, cx, cy, cifra, lat=260, inalt=620, px=200):
    dreptunghi(d, (cx - lat / 2, cy - inalt / 2), (cx + lat / 2, cy + inalt / 2), PORTOCALIU, PAINE, 10, 90)
    text(d, (cx, cy), cifra, px, MOV, bold=True)


def umplutura(d, cx, cy, t, lat=340, inalt=480, px=200, col=ROZ):
    dreptunghi(d, (cx - lat / 2, cy - inalt / 2), (cx + lat / 2, cy + inalt / 2), col, UMPLUTURA, 10, 40)
    text(d, (cx, cy), t, px, col, bold=True)


def sandvis(d, x0, cy, bucati, sume, pas=440, eticheta=True):
    """bucati: cifrele de pe rând (prima și ultima sunt felii); sume: textul mic de deasupra umpluturilor."""
    xs = [x0 + i * pas for i in range(len(bucati))]
    for i, (x, b) in enumerate(zip(xs, bucati)):
        if i in (0, len(bucati) - 1):
            felie(d, x, cy, b)
            if eticheta:
                text(d, (x, cy + 400), "felia", 56, GRI)
        else:
            umplutura(d, x, cy, b)
            text(d, (x, cy - 320), sume[i - 1], 72, ROZ, bold=True)
            if eticheta:
                text(d, (x, cy + 400), "umplutura", 56, GRI)
    return xs


def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pe abac: 43 × 11 = 473", 120, MOV, bold=True)
    abac(d, 420, 420, (4, 7, 3), "473", goala=1)
    x = 1850
    randuri = [
        ("43 × 11 are patru înmulțiri mici,", MOV, 70, False),
        ("toate „ori 1”.", MOV, 70, False),
        ("", MOV, 40, False),
        ("Pe tija zecilor ajung două:", ROZ, 76, True),
        ("una vine din 4, alta din 3.", ROZ, 76, True),
        ("", MOV, 40, False),
        ("Bilele le adună singure:", MOV, 70, False),
        ("4 + 3 = 7", ROZ, 130, True),
        ("", MOV, 40, False),
        ("În față rămâne 4, la coadă 3.", GRI, 64, False),
    ]
    y = 640
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.5)
    subsol(d, 3508, 2480)
    return img


def sandvisul_43():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Sandvișul lui 11: 43 × 11", 120, MOV, bold=True)
    text(d, (1754, 300), "Prima cifră, suma vecinilor, ultima cifră", 64, GRI)
    xs = sandvis(d, 520, 1150, ["4", "7", "3"], ["4 + 3"])
    text(d, (xs[1], 1880), "43 × 11 = 473", 150, MOV, bold=True)
    # De ce: 430 + 43, unul sub altul
    dreptunghi(d, (2020, 470), (3340, 2150), GRI_DESCHIS, None, 6, 40)
    text(d, (2680, 580), "De ce?", 90, MOV, bold=True)
    text(d, (2680, 700), "× 11 = × 10, plus încă o dată", 54, GRI)
    col_x = (2330, 2530, 2730)
    dreptunghi(d, (col_x[1] - 90, 820), (col_x[1] + 90, 1780), ROZ, None, 8, 30)
    randuri = [("430", 960, MOV), ("43", 1200, MOV), ("473", 1560, MOV)]
    for nr, y, col in randuri:
        for i, c in enumerate(reversed(nr)):
            x = col_x[2 - i]
            text(d, (x, y), c, 150, ROZ if i == 1 else col, bold=True)  # zecile, cu roz
    text(d, (2170, 1200), "+", 130, MOV, bold=True)
    linie(d, (2150, 1370), (2860, 1370), MOV, 10)
    text(d, (2890, 960), "43 × 10", 50, GRI, ancora="lm")
    text(d, (2890, 1200), "43", 50, GRI, ancora="lm")
    text(d, (2680, 1960), "La zeci se întâlnesc 3 și 4.", 60, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def cutie(d, cx, cy, t, col, lat=300, inalt=300, px=170, umplere=None):
    dreptunghi(d, (cx - lat / 2, cy - inalt / 2), (cx + lat / 2, cy + inalt / 2), col, umplere, 8, 36)
    text(d, (cx, cy), t, px, MOV, bold=True)


def transportul_68():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "68 × 11: când umplutura trece de 9", 116, MOV, bold=True)
    text(d, (1754, 300), "Unul trece în felia din stânga, ca bila pe abac", 64, GRI)
    xs = (420, 820, 1220)
    y1, y2 = 820, 1560
    text(d, (xs[1], y1 - 250), "6 + 8", 72, ROZ, bold=True)
    cutie(d, xs[0], y1, "6", PORTOCALIU, umplere=PAINE)
    cutie(d, xs[1], y1, "14", ROZ, umplere=UMPLUTURA)
    cutie(d, xs[2], y1, "8", PORTOCALIU, umplere=PAINE)
    # 1 din 14 pleacă spre felia din stânga
    sageata(d, (xs[1] - 70, y1 + 170), (xs[0] + 60, y2 - 180), PORTOCALIU, 14, 60)
    text(d, (xs[0] + 250, (y1 + y2) / 2 + 30), "+1", 90, PORTOCALIU, bold=True, ancora="lm")
    cutie(d, xs[0], y2, "7", PORTOCALIU, umplere=PAINE)
    cutie(d, xs[1], y2, "4", ROZ, umplere=UMPLUTURA)
    cutie(d, xs[2], y2, "8", PORTOCALIU, umplere=PAINE)
    text(d, (xs[1], 2000), "68 × 11 = 748", 140, MOV, bold=True)
    # dreapta: numărul din minte crește
    x = 1800
    dreptunghi(d, (x - 80, 470), (3340, 2150), GRI_DESCHIS, None, 6, 40)
    text(d, (x, 580), "Numărul din minte crește:", 64, GRI, ancora="lm")
    text(d, (x, 680), "ce am, ori 10, plus bucata nouă", 64, GRI, ancora="lm")
    pasi = [("6", "6"), ("6 × 10 + 14 = 74", "74"), ("74 × 10 + 8 = 748", "748")]
    y = 880
    for calc, minte in pasi:
        text(d, (x, y), calc, 90, MOV, bold=True, ancora="lm")
        text(d, (3260, y), minte, 90, TURCOAZ, bold=True, ancora="rm")
        y += 190
    linie(d, (x, 1440), (3260, 1440), GRI, 6)
    text(d, (x, 1560), "Privirea înainte:", 64, PORTOCALIU, bold=True, ancora="lm")
    text(d, (x, 1680), "6 + 8 trece de 9,", 80, PORTOCALIU, bold=True, ancora="lm")
    text(d, (x, 1800), "deci încep direct cu 7.", 80, PORTOCALIU, bold=True, ancora="lm")
    text(d, (x, 1970), "Verificare: 680 + 68 = 748", 60, GRI, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def trei_cifre():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "234 × 11: sandvișul cu două umpluturi", 116, MOV, bold=True)
    text(d, (1754, 300), "Fiecare pereche de cifre vecine face o umplutură", 64, GRI)
    xs = sandvis(d, 1754 - 1.5 * 520, 1150, ["2", "5", "7", "4"], ["2 + 3", "3 + 4"], pas=520)
    text(d, (1754, 1880), "234 × 11 = 2574", 150, MOV, bold=True)
    text(d, (1754, 2110), "Verificare: 2340 + 234 = 2574", 64, GRI)
    subsol(d, 3508, 2480)
    return img


FISA_FARA = ["52", "36", "17", "63"]
FISA_CU = ["57", "84", "39", "98"]


def rand_fisa(d, y, nr, model=False):
    col = GRI if model else MOV
    text(d, (180, y + 90), f"{nr} × 11", 96, MOV, bold=True, ancora="lm")
    xs = (870, 1190, 1510)
    for k, x in enumerate(xs):
        et = "felia" if k != 1 else "umplutura"
        dreptunghi(d, (x - 130, y), (x + 130, y + 180), col, None, 6, 24)
        text(d, (x, y + 220), et, 36, GRI)
    text(d, (1740, y + 90), "=", 90, MOV, bold=True)
    dreptunghi(d, (1860, y), (2300, y + 180), col, None, 6, 24)
    if model:
        a, b = int(nr[0]), int(nr[1])
        for x, t in zip(xs, (nr[0], str(a + b), nr[1])):
            text(d, (x, y + 90), t, 90, GRI, bold=True)
        text(d, (2080, y + 90), str(int(nr) * 11), 96, GRI, bold=True)


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Sandvișul lui 11", 110, MOV, bold=True)
    text(d, (160, 330), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 450), "1. Feliile: prima cifră și ultima cifră, așa cum sunt.", 48, MOV, ancora="lm")
    text(d, (160, 520), "2. Umplutura: suma celor două cifre.", 48, MOV, ancora="lm")
    text(d, (160, 590), "3. Dacă umplutura trece de 9, adaugi 1 la felia din stânga.", 48, MOV, ancora="lm")
    y = 720
    text(d, (160, y - 40), "Model:", 44, GRI, bold=True, ancora="lm")
    rand_fisa(d, y, "43", model=True)
    y += 300
    linie(d, (160, y - 40), (2320, y - 40), GRI_DESCHIS, 4)
    for nr in FISA_FARA:
        rand_fisa(d, y, nr)
        y += 280
    text(d, (160, y + 10), "Aici umplutura trece de 9:", 52, MOV, bold=True, ancora="lm")
    y += 90
    for nr in FISA_CU:
        rand_fisa(d, y, nr)
        y += 280
    subsol(d, 2480, 3508)
    return img


# Jocul „Ce se ascunde în 11?”: pagina 1 fără transport, pagina 2 cu transport (varianta grea).
DA_1 = [473, 286, 594, 363, 792, 154, 385, 682, 176, 891, 253, 495]
NU_1 = [474, 386, 592, 463, 285, 197, 683, 265]
DA_2 = [748, 803, 913, 616, 957, 715, 836, 858, 979, 319]
NU_2 = [738, 813, 626, 947, 725, 846, 868, 969, 329, 904]


def amestec(da, nu):
    """Ordine fixă, amestecată: da și nu alternează neregulat, ca să nu se ghicească după loc."""
    rez, i, j = [], 0, 0
    tipar = "ddnddndnddndndnddndn"
    for t in tipar:
        if t == "d" and i < len(da):
            rez.append(da[i]); i += 1
        elif j < len(nu):
            rez.append(nu[j]); j += 1
        else:
            rez.append(da[i]); i += 1
    return rez + da[i:] + nu[j:]


def cartonase_joc():
    p1 = cartonase(amestec(DA_1, NU_1), 190, MOV)
    p2 = cartonase(amestec(DA_2, NU_2), 190, ROZ)
    # pe pagina 2, „greu” în colțul fiecărui cartonaș, ca pachetele să se deosebească și la print alb-negru
    from PIL import ImageDraw
    d = ImageDraw.Draw(p2[0])
    lat, inalt, marg, spatiu = 530, 610, 120, 40
    for i in range(20):
        x = marg + (i % 4) * (lat + spatiu)
        y = 180 + (i // 4) * (inalt + spatiu)
        text(d, (x + lat - 50, y + inalt - 55), "greu", 40, GRI, bold=True, ancora="rm")
    return p1 + p2


if __name__ == "__main__":
    for nr in ["43"] + FISA_FARA + FISA_CU:  # răspunsurile fișei, cu regula și cu produsul
        a, b = int(nr[0]), int(nr[1])
        assert a * 100 + (a + b) * 10 + b == int(nr) * 11
        print(f"{nr} × 11 = {int(nr) * 11}", "(transport)" if a + b > 9 else "")
    for n in DA_1 + DA_2:
        assert n % 11 == 0, n
    for n in NU_1 + NU_2:
        assert n % 11 != 0, n
    assert all((n // 100) + (n % 10) == (n // 10) % 10 for n in DA_1)
    assert all((n // 100) + (n % 10) - 11 == (n // 10) % 10 for n in DA_2)
    n = "2.02 - "
    salveaza([sandvisul_43()], IESIRE / (n + "1 Sandvisul lui 11, 43 ori 11"))
    salveaza([pe_abac()], IESIRE / (n + "2 Pe abac, 43 ori 11"))
    salveaza([transportul_68()], IESIRE / (n + "3 68 ori 11, cand umplutura trece de 9"))
    salveaza([trei_cifre()], IESIRE / (n + "4 234 ori 11, doua umpluturi"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, sandvisul lui 11"))
    salveaza(cartonase_joc(), IESIRE / (n + "6 Cartonase pentru jocul Ce se ascunde in 11"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
