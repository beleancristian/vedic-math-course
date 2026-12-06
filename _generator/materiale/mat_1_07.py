"""Materialele de printat pentru ghidul 1.07 - Calculul de la stânga la dreapta.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_1_07.py``.
Scrie în `Ghiduri de predare/Treapta 1/1.07 - Calculul de la stanga la dreapta/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = RADACINA / "Ghiduri de predare" / "Treapta 1" / "1.07 - Calculul de la stanga la dreapta" / "Materiale"


# --- unelte proprii -------------------------------------------------------

def bila_mica(d, x, y, activa, k):
    w, h, v = 115 * k, 48 * k, 50 * k
    pts = [(x - w, y), (x - v, y - h), (x + v, y - h), (x + w, y), (x + v, y + h), (x - v, y + h)]
    d.polygon([(a * S, b * S) for a, b in pts], fill=MOV if activa else GRI_DESCHIS,
              outline=MOV if activa else GRI, width=max(2, int(4 * k * S)))


def abac_mic(d, x0, y0, cifre, eticheta, incadrata=None, k=0.6):
    """Același soroban ca `desen.abac`, micșorat cu factorul k (4 abacuri de 3 tije încap pe o pagină)."""
    n = len(cifre)
    nume = ["sute", "zeci", "unități"][3 - n:]
    lat, inalt, grinda = (120 + 320 * n) * k, 1200 * k, 330 * k
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV, None, 12, 16)
    linie(d, (x0, y0 + grinda), (x0 + lat, y0 + grinda), MOV, 12)
    for i, (cifra, nm) in enumerate(zip(cifre, nume)):
        x = x0 + (220 + i * 320) * k
        if incadrata == i:
            dreptunghi(d, (x - 150 * k, y0 + 14), (x + 150 * k, y0 + inalt - 14), ROZ, None, 9, 22)
        linie(d, (x, y0 + 8), (x, y0 + inalt - 8), GRI, 5)
        sus = cifra >= 5
        bila_mica(d, x, y0 + (grinda - 58 * k if sus else 70 * k), sus, k)
        jos = cifra % 5
        for j in range(4):
            y = y0 + grinda + (60 + j * 100) * k if j < jos else y0 + inalt - (60 + (3 - j) * 100) * k
            bila_mica(d, x, y, j < jos, k)
        text(d, (x, y0 + inalt + 50), nm, 40, GRI)
    text(d, (x0 + lat / 2, y0 + inalt + 170), eticheta, 110, MOV, bold=True)
    return lat


def sageata(d, a, b, col, grosime=14):
    """Săgeată orizontală de la a la b (b la dreapta lui a)."""
    linie(d, a, (b[0] - 50, b[1]), col, grosime)
    d.polygon([((b[0] - 70) * S, (b[1] - 40) * S), (b[0] * S, b[1] * S), ((b[0] - 70) * S, (b[1] + 40) * S)], fill=col)


def arc_privire(d, x1, x2, y, col, h=110, grosime=12):
    """Arc deasupra coloanelor, de la coloana x1 spre coloana din dreapta x2, cu vârful în x2."""
    d.arc([x1 * S, (y - h) * S, x2 * S, (y + h) * S], 180, 360, fill=col, width=int(grosime * S))
    d.polygon([((x2 - 28) * S, (y - 60) * S), ((x2 + 28) * S, (y - 60) * S), (x2 * S, (y + 4) * S)], fill=col)


def coloane(d, xs, y, sus, jos, semn, px=150, pas=190):
    """Scrie două numere unul sub altul, cifră sub cifră, pe coloanele xs, și linia de sub ele."""
    for x, c in zip(xs[-len(str(sus)):], str(sus)):
        text(d, (x, y), c, px, MOV, bold=True)
    for x, c in zip(xs[-len(str(jos)):], str(jos)):
        text(d, (x, y + pas), c, px, MOV, bold=True)
    text(d, (xs[0] - 170, y + pas), semn, px, MOV, bold=True)
    linie(d, (xs[0] - 240, y + pas + 110), (xs[-1] + 90, y + pas + 110), MOV, 10)


def casuta(d, c, lat, inalt, cifra=None, col=ROZ, px=150, grosime=6):
    x, y = c
    dreptunghi(d, (x - lat / 2, y - inalt / 2), (x + lat / 2, y + inalt / 2), col, None, grosime, 24)
    if cifra is not None:
        text(d, (x, y), str(cifra), px, col, bold=True)


# --- 1. Pe abac, 436 + 287 --------------------------------------------------

def pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Pe abac: 436 + 287, de la stânga", 120, MOV, bold=True)
    k = 0.6
    lat = (120 + 320 * 3) * k
    xs = [130, 1000, 1870, 2740]
    stari = [((4, 3, 6), "436", None), ((6, 3, 6), "636", 0), ((7, 1, 6), "716", 0), ((7, 2, 3), "723", 1)]
    for x0, (cifre, et, inc) in zip(xs, stari):
        abac_mic(d, x0, 520, cifre, et, inc, k)
    for i, sus in enumerate(["+ 2 sute", "+ 8 zeci", "+ 7"]):
        a, b = xs[i] + lat + 20, xs[i + 1] - 20
        sageata(d, (a, 880), (b, 880), ROZ)
        text(d, ((a + b) / 2, 800), sus, 50, ROZ, bold=True)
    # sub abacuri, ce s-a schimbat pe tija din stânga
    text(d, (xs[2] + lat / 2, 1520), "sutele: 6 a devenit 7", 50, ROZ, bold=True)
    text(d, (xs[3] + lat / 2, 1520), "zecile: 1 a devenit 2", 50, ROZ, bold=True)
    dreptunghi(d, (420, 1900), (3088, 2280), GRI_DESCHIS, GRI_DESCHIS, 4, 40)
    text(d, (1754, 2010), "Pe abac, tija din stânga mai primește o bilă.", 76, MOV, bold=True)
    text(d, (1754, 2160), "Cifra pusă prima dată nu rămâne mereu așa.", 76, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


# --- 2. Corectez din mers ----------------------------------------------------

def corectez_din_mers():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Drumul „corectez din mers”", 120, MOV, bold=True)
    text(d, (1754, 300), "Ții în minte un număr care crește, ca pe abac", 64, GRI)
    xs = [430, 620, 810]
    coloane(d, xs, 760, 436, 287, "+")
    randuri = [
        ("sutele", "4 + 2 = 6", "6", "6", "6 sute"),
        ("zecile", "3 + 8 = 11", "6 × 10 + 11", "71", "60 de zeci și încă 11 zeci"),
        ("unitățile", "6 + 7 = 13", "71 × 10 + 13", "723", "710 și încă 13"),
    ]
    y = 620
    for i, (nume, bucata, calcul, minte, vorbe) in enumerate(randuri):
        col = [TURCOAZ, PORTOCALIU, ROZ][i]
        text(d, (1250, y), nume, 64, col, bold=True, ancora="lm")
        text(d, (1250, y + 100), bucata, 64, MOV, ancora="lm")
        text(d, (1900, y + 10), calcul, 72, MOV, ancora="lm")
        text(d, (1900, y + 110), vorbe, 48, GRI, ancora="lm")
        casuta(d, (2900, y + 50), 520, 220, minte, col, 130)
        y += 400
    text(d, (2900, 450), "în minte", 56, GRI)
    dreptunghi(d, (500, 1930), (3008, 2240), GRI_DESCHIS, GRI_DESCHIS, 4, 40)
    text(d, (1754, 2020), "La fiecare coloană: ce am, ori 10, plus bucata nouă.", 72, MOV, bold=True)
    text(d, (1754, 2150), "6, apoi 71, apoi 723", 64, MOV)
    subsol(d, 3508, 2480)
    return img


# --- 3. Mă uit înainte (adunare) -------------------------------------------

def ma_uit_inainte():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Drumul „mă uit înainte”", 120, MOV, bold=True)
    text(d, (1754, 300), "Înainte să spui o cifră, te uiți la coloana din dreapta", 64, GRI)
    xs = [900, 1500, 2100]
    coloane(d, xs, 800, 436, 287, "+", 170, 230)
    # privirea înainte: de la fiecare coloană spre cea din dreapta ei
    arc_privire(d, xs[0] + 20, xs[1] - 30, 640, PORTOCALIU, 140)
    arc_privire(d, xs[1] + 30, xs[2] - 30, 640, ROZ, 140)
    text(d, ((xs[0] + xs[1]) / 2, 440), "3 + 8 = 11", 56, PORTOCALIU, bold=True)
    text(d, ((xs[1] + xs[2]) / 2, 440), "6 + 7 = 13", 56, ROZ, bold=True)
    cifre = [7, 2, 3]
    note = [("4 + 2 = 6", "vecinul trece: 7"), ("11, păstrez 1", "vecinul trece: 2"), ("13, păstrez 3", "")]
    cols = [TURCOAZ, PORTOCALIU, ROZ]
    for x, c, (n1, n2), col in zip(xs, cifre, note, cols):
        casuta(d, (x, 1390), 260, 260, c, col, 170)
        text(d, (x, 1640), n1, 54, MOV)
        if n2:
            text(d, (x, 1730), n2, 54, col, bold=True)
    text(d, (2750, 1230), "rezultatul", 56, GRI)
    text(d, (2750, 1390), "723", 150, MOV, bold=True)
    dreptunghi(d, (400, 1930), (3108, 2240), GRI_DESCHIS, GRI_DESCHIS, 4, 40)
    text(d, (1754, 2020), "Cifra coloanei, plus 1 dacă vecinul din dreapta", 72, MOV, bold=True)
    text(d, (1754, 2150), "trece peste zece (dă 10 sau mai mult).", 72, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


# --- 4. Scăderea, cu privirea înainte --------------------------------------

def scaderea():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Scăderea: 813 − 345, cu privirea înainte", 110, MOV, bold=True)
    text(d, (1754, 300), "Sus e mai mic la vecinul din dreapta? Atunci cifra ta scade cu 1.", 60, GRI)
    xs = [900, 1500, 2100]
    coloane(d, xs, 800, 813, 345, "−", 170, 230)
    arc_privire(d, xs[0] + 20, xs[1] - 30, 640, PORTOCALIU, 140)
    arc_privire(d, xs[1] + 30, xs[2] - 30, 640, ROZ, 140)
    text(d, ((xs[0] + xs[1]) / 2, 440), "sus 1, jos 4: mai mic", 50, PORTOCALIU, bold=True)
    text(d, ((xs[1] + xs[2]) / 2, 440), "sus 3, jos 5: mai mic", 50, ROZ, bold=True)
    cifre = [4, 6, 8]
    note = [("8 − 3 = 5", "vecinul cere 1: 4"), ("11 − 4 = 7", "vecinul cere 1: 6"), ("13 − 5 = 8", "")]
    cols = [TURCOAZ, PORTOCALIU, ROZ]
    for x, c, (n1, n2), col in zip(xs, cifre, note, cols):
        casuta(d, (x, 1390), 260, 260, c, col, 170)
        text(d, (x, 1640), n1, 54, MOV)
        if n2:
            text(d, (x, 1730), n2, 54, col, bold=True)
    text(d, (2750, 1230), "rezultatul", 56, GRI)
    text(d, (2750, 1390), "468", 150, MOV, bold=True)
    dreptunghi(d, (400, 1930), (3108, 2240), GRI_DESCHIS, GRI_DESCHIS, 4, 40)
    text(d, (1754, 2020), "Sus minus jos, minus 1 dacă la vecinul din dreapta", 72, MOV, bold=True)
    text(d, (1754, 2150), "sus e mai mic. Verific: 468 + 345 = 813", 72, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


# --- 5. Fișa copilului -------------------------------------------------------

def exercitiu_coloane(d, x, y, sus, jos, semn, verific=False, pas=150, px=96):
    """Un exercițiu pe coloane, cu căsuțe goale sub fiecare coloană (cifrele se scriu de la stânga)."""
    n = max(len(str(sus)), len(str(jos)))
    xs = [x + 200 + i * pas for i in range(n)]
    for xx, c in zip(xs[-len(str(sus)):], str(sus)):
        text(d, (xx, y), c, px, MOV, bold=True)
    for xx, c in zip(xs[-len(str(jos)):], str(jos)):
        text(d, (xx, y + 125), c, px, MOV, bold=True)
    text(d, (xs[0] - 120, y + 125), semn, px, MOV, bold=True)
    linie(d, (xs[0] - 170, y + 205), (xs[-1] + 70, y + 205), MOV, 6)
    for xx in xs:
        dreptunghi(d, (xx - 60, y + 240), (xx + 60, y + 380), MOV, None, 4, 14)
    if verific:
        text(d, (xs[0] - 170, y + 460), f"Verific: ____ + {jos} = {sus}", 44, MOV, ancora="lm")


def numar_din_minte(d, x, y, sus, jos):
    """Un exercițiu pentru drumul „corectez din mers”: căsuțe pentru numărul din minte după fiecare coloană."""
    text(d, (x, y), f"{sus} + {jos}", 80, MOV, bold=True, ancora="lm")
    n = len(str(sus))
    xx = x + 560
    for i in range(n):
        dreptunghi(d, (xx, y - 70), (xx + 250, y + 70), MOV, None, 4, 14)
        xx += 250
        if i < n - 1:
            text(d, (xx + 55, y), "→", 64, GRI)
            xx += 110


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "De la stânga la dreapta", 100, MOV, bold=True)
    text(d, (160, 320), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 450), "1. Scrie rezultatul de la stânga. Înainte de fiecare cifră,", 52, MOV, bold=True, ancora="lm")
    text(d, (220, 520), "uită-te la coloana din dreapta.", 52, MOV, bold=True, ancora="lm")
    adunari = [(58, 27), (46, 38), (675, 248), (364, 452), (529, 286), (147, 385)]
    for i, (a, b) in enumerate(adunari):
        exercitiu_coloane(d, 120 + (i % 3) * 780, 660 + (i // 3) * 500, a, b, "+")
    text(d, (160, 1720), "2. Corectez din mers: scrie numărul din minte după fiecare coloană.", 52, MOV, bold=True, ancora="lm")
    for i, (a, b) in enumerate([(58, 67), (83, 49), (374, 258), (456, 348)]):
        numar_din_minte(d, 220, 1860 + i * 180, a, b)
    text(d, (160, 2620), "3. Scade de la stânga, apoi verifică prin adunare.", 52, MOV, bold=True, ancora="lm")
    for i, (a, b) in enumerate([(72, 38), (731, 356), (634, 271), (842, 567)]):
        exercitiu_coloane(d, 30 + i * 600, 2760, a, b, "−", verific=True, pas=130, px=90)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "1.07 - "
    salveaza([pe_abac()], IESIRE / (n + "1 Pe abac, 436 plus 287"))
    salveaza([corectez_din_mers()], IESIRE / (n + "2 Corectez din mers"))
    salveaza([ma_uit_inainte()], IESIRE / (n + "3 Ma uit inainte"))
    salveaza([scaderea()], IESIRE / (n + "4 Scaderea, 813 minus 345"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, de la stanga la dreapta"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
