"""Materialele de printat pentru ghidul 4.11 - Rădăcina oricărui număr (rădăcina pătrată generală, Vargamūla).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_11.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.11 - Radacina oricarui numar/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, TURCOAZ, VERDE,
                   dreptunghi, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.11 - Radacina oricarui numar" / "Materiale")


def pasi(n):
    """Drumul metodei pentru un număr de 4 cifre; verifică la final că rădăcina și restul sunt corecte."""
    s = str(n)
    fata, penultima, ultima = int(s[:-2]), int(s[-2]), int(s[-1])
    a = math.isqrt(fata)
    r = fata - a * a
    imp = 2 * a
    w = r * 10 + penultima
    q = w // imp
    zece = q > 9
    if zece:
        q = 9
    r2 = w - q * imp
    q0, r0 = q, r2
    corecturi = 0
    while r2 * 10 + ultima - q * q < 0:
        q -= 1
        r2 += imp
        corecturi += 1
    rest = r2 * 10 + ultima - q * q
    rad = a * 10 + q
    assert rad == math.isqrt(n) and rest == n - rad * rad, n
    return dict(fata=fata, a=a, r=r, imp=imp, w=w, q0=q0, r0=r0, zece=zece, corecturi=corecturi,
                q=q, r2=r2, ultima=ultima, rad=rad, rest=rest)


def cadru(d, x0, y0, x1, y1, titlu, col, randuri, cheie=None, px=62):
    dreptunghi(d, (x0, y0), (x1, y1), col, None, 8, 36)
    text(d, (x0 + 60, y0 + 85), titlu, 62, col, bold=True, ancora="lm")
    y = y0 + 195
    for t, c in randuri:
        text(d, (x0 + 60, y), t, px, c, bold=True, ancora="lm")
        y += 95
    if cheie:
        eticheta, valoare = cheie
        text(d, (x1 - 60, y0 + 85), eticheta, 48, GRI, ancora="rm")
        text(d, (x1 - 70, y1 - 100), valoare, 120, col, bold=True, ancora="rm")


def patratul_lui_46():
    img, d = pagina(A4_LAT)
    text(d, (1754, 150), "De unde vine împărțitorul", 116, MOV, bold=True)
    text(d, (1754, 275), "Pătratul lui 46, tăiat în bucăți: latura e 40 și încă 6", 60, GRI)
    x0, y0, mare, mic = 300, 480, 1250, 420
    xm, ym = x0 + mare, y0 + mare
    xf, yf = xm + mic, ym + mic
    # bucata mare, cele două fâșii și colțul
    dreptunghi(d, (x0, y0), (xm, ym), MOV, GRI_DESCHIS, 8, 0)
    text(d, ((x0 + xm) / 2, (y0 + ym) / 2 - 90), "40 × 40", 90, MOV, bold=True)
    text(d, ((x0 + xm) / 2, (y0 + ym) / 2 + 60), "1600", 150, MOV, bold=True)
    for a, b in (((xm, y0), (xf, ym)), ((x0, ym), (xm, yf))):
        dreptunghi(d, a, b, PORTOCALIU, ALB, 8, 0)
        cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        text(d, (cx, cy - 60), "40 × 6", 66, PORTOCALIU, bold=True)
        text(d, (cx, cy + 50), "240", 100, PORTOCALIU, bold=True)
    dreptunghi(d, (xm, ym), (xf, yf), TURCOAZ, ALB, 8, 0)
    text(d, ((xm + xf) / 2, (ym + yf) / 2 - 60), "6 × 6", 66, TURCOAZ, bold=True)
    text(d, ((xm + xf) / 2, (ym + yf) / 2 + 50), "36", 100, TURCOAZ, bold=True)
    # etichetele laturilor
    text(d, ((x0 + xm) / 2, y0 - 55), "40", 70, MOV, bold=True)
    text(d, ((xm + xf) / 2, y0 - 55), "6", 70, TURCOAZ, bold=True)
    text(d, (x0 - 70, (y0 + ym) / 2), "40", 70, MOV, bold=True)
    text(d, (x0 - 70, (ym + yf) / 2), "6", 70, TURCOAZ, bold=True)
    # explicația din dreapta
    x = 2180
    randuri = [
        ("Toate bucățile:", GRI, 54, False),
        ("1600 + 240 + 240 + 36 = 2116", MOV, 66, True),
        ("", MOV, 30, False),
        ("Scoți pătratul mare:", GRI, 54, False),
        ("2116 − 1600 = 516", MOV, 78, True),
        ("", MOV, 30, False),
        ("Cele două fâșii fac 480:", PORTOCALIU, 60, True),
        ("de 2 ori 40, ori cifra nouă.", PORTOCALIU, 54, False),
        ("", MOV, 20, False),
        ("De aceea împarți la dublul", ROZ, 60, True),
        ("primei cifre: 516 la 80 dă 6,", ROZ, 60, True),
        ("adică, fără zerouri, 51 la 8.", ROZ, 54, False),
        ("", MOV, 30, False),
        ("Colțul care rămâne: 36,", TURCOAZ, 60, True),
        ("pătratul cifrei noi, 6 × 6.", TURCOAZ, 54, False),
    ]
    y = 560
    for t, col, px, b in randuri:
        if t:
            text(d, (x, y), t, px, col, bold=b, ancora="lm")
        y += int(px * 1.6)
    subsol(d, 3508, 2480)
    return img


def pe_pasi_2116():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Rădăcina lui 2116, pe pași", 116, MOV, bold=True)
    text(d, (1754, 285), "Prima cifră din partea din față, a doua dintr-o împărțire, apoi verificarea", 60, GRI)
    # numărul, cu cifrele colorate după rolul lor
    text(d, (330, 800), "√", 220, GRI, bold=True)
    text(d, (560, 800), "21", 230, ROZ, bold=True)
    text(d, (790, 800), "1", 230, PORTOCALIU, bold=True)
    text(d, (960, 800), "6", 230, TURCOAZ, bold=True)
    legenda = [("21: partea din față", ROZ), ("1: vine după rest, la împărțire", PORTOCALIU),
               ("6: vine după rest, la verificare", TURCOAZ)]
    y = 1080
    for t, col in legenda:
        text(d, (200, y), t, 50, col, bold=True, ancora="lm")
        y += 90
    dreptunghi(d, (240, 1500), (1120, 1950), MOV, None, 8, 36)
    text(d, (680, 1590), "rădăcina", 52, GRI)
    text(d, (680, 1760), "46", 200, MOV, bold=True)
    x0, x1 = 1250, 3350
    cadru(d, x0, 400, x1, 790, "1. Partea din față: 21", ROZ,
          [("Cel mai mare pătrat cuprins: 16 = 4 × 4", MOV), ("Prima cifră 4, restul 21 − 16 = 5", MOV)],
          ("prima cifră", "4"))
    cadru(d, x0, 830, x1, 1120, "2. Împărțitorul", PORTOCALIU,
          [("Dublul primei cifre: 2 × 4 = 8", MOV)], ("împărțitorul", "8"))
    cadru(d, x0, 1160, x1, 1550, "3. Cifra a doua", PORTOCALIU,
          [("Restul 5 în fața lui 1: 51", MOV), ("51 la 8 dă 6, rest 3", MOV)], ("rădăcina", "46"))
    cadru(d, x0, 1590, x1, 1980, "4. Verificarea", TURCOAZ,
          [("Restul 3 în fața lui 6: 36", MOV), ("Scazi pătratul cifrei noi: 36 − 6 × 6 = 0", MOV)],
          ("rămâne", "0"))
    text(d, (1754, 2150), "Rămâne 0: 2116 iese exact, √2116 = 46.", 76, MOV, bold=True)
    text(d, (1754, 2270), "Dacă rămâne altceva, acela e restul: numărul e cu atât mai mare decât pătratul rădăcinii.",
         48, GRI)
    subsol(d, 3508, 2480)
    return img


def corecturile():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Cele două corecturi", 116, MOV, bold=True)
    text(d, (1754, 285), "Le știi de la Împărțirea pe un rând", 60, GRI)
    stanga = [
        ("14: pătratul cuprins 9, deci 3, rest 5", MOV),
        ("Împărțitorul: 6", MOV),
        ("54 la 6 dă 9, rest 0", MOV),
        ("Verificarea: 04 − 81 iese negativ!", ROZ),
        ("Cifra scade cu 1: 8", VERDE),
        ("Restul crește cu 6: 0 + 6 = 6", VERDE),
        ("64 − 64 = 0", MOV),
    ]
    dreapta = [
        ("24: pătratul cuprins 16, deci 4, rest 8", MOV),
        ("Împărțitorul: 8", MOV),
        ("80 la 8 ar da 10!", ROZ),
        ("O cifră e cel mult 9: pui 9", VERDE),
        ("Restul: 80 − 72 = 8", VERDE),
        ("Verificarea: 81 − 81 = 0", MOV),
    ]
    for (x0, x1, titlu, randuri, rez, col) in (
            (150, 1700, "√1444: cifra e prea mare", stanga, "√1444 = 38", ROZ),
            (1810, 3360, "√2401: împărțirea dă 10", dreapta, "√2401 = 49", PORTOCALIU)):
        dreptunghi(d, (x0, 420), (x1, 1760), col, None, 8, 36)
        text(d, (x0 + 60, 510), titlu, 66, col, bold=True, ancora="lm")
        y = 660
        for t, c in randuri:
            text(d, (x0 + 60, y), t, 56, c, bold=True, ancora="lm")
            y += 118
        text(d, ((x0 + x1) / 2, 1640), rez, 100, MOV, bold=True)
    text(d, (1754, 1930), "Iese negativ: cifra scade cu 1, restul crește cu împărțitorul.", 70, ROZ, bold=True)
    text(d, (1754, 2060), "Împărțirea dă 10 sau mai mult: pui 9.", 70, PORTOCALIU, bold=True)
    text(d, (1754, 2200), "La sfârșit: rădăcina × rădăcina + restul trebuie să dea numărul.", 54, GRI)
    subsol(d, 3508, 2480)
    return img


# (număr, observația de pe fișă); primul e modelul, completat
FISA = [(2116, ""), (6724, ""), (1849, ""), (7777, ""), (1521, "Atenție: împărțirea dă 10"),
        (4321, "Atenție: o corectură")]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Rădăcina oricărui număr", 104, MOV, bold=True)
    text(d, (160, 310), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (160, 415), "La fiecare număr: partea din față, împărțitorul, împărțirea, verificarea.", 46, MOV,
         ancora="lm")
    text(d, (160, 480), "La sfârșit verifici: rădăcina × rădăcina + restul trebuie să dea numărul.", 40, GRI,
         ancora="lm")
    y0, pas_y = 580, 470
    for k, (n, nota) in enumerate(FISA):
        y = y0 + k * pas_y
        p = pasi(n)
        model = k == 0
        col = GRI if model else MOV
        if k == 1:
            linie(d, (160, y - 30), (2320, y - 30), GRI_DESCHIS, 4)
        text(d, (160, y + 70), f"√{n}", 96, col, bold=True, ancora="lm")
        if model:
            text(d, (160, y + 190), "Model", 44, GRI, bold=True, ancora="lm")
        if nota:
            text(d, (160, y + 190), nota, 36, ROZ, bold=True, ancora="lm")
        x = 820
        if model:
            randuri = [f"Partea din față {p['fata']}   prima cifră {p['a']}   rest {p['r']}",
                       f"Împărțitorul {p['imp']}",
                       f"Împart: {p['w']} la {p['imp']} dă {p['q']}, rest {p['r2']}",
                       f"Verific: {p['r2'] * 10 + p['ultima']} − {p['q'] ** 2} rămâne {p['rest']}"]
            final = f"Rădăcina {p['rad']}   rest {p['rest']}"
        else:
            randuri = ["Partea din față ____   prima cifră ____   rest ____",
                       "Împărțitorul ____",
                       "Împart: ____ la ____ dă ____, rest ____",
                       "Verific: ____ − ____ rămâne ____"]
            final = "Rădăcina ______   rest ______"
        yy = y + 20
        for t in randuri:
            text(d, (x, yy), t, 46, col, ancora="lm")
            yy += 82
        text(d, (x, yy + 10), final, 52, col, bold=True, ancora="lm")
    subsol(d, 2480, 3508)
    return img


def tabelul_patratelor():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Tabelul pătratelor", 110, MOV, bold=True)
    text(d, (1240, 320), "De la 1 la 31. Îl ții la vedere la numerele de 5 cifre.", 54, GRI)
    col_x = [230, 790, 1350, 1910]
    for i in range(31):
        n = i + 1
        c, r = i // 8, i % 8
        x, y = col_x[c], 560 + r * 340
        culoare = GRI if n < 10 else MOV
        text(d, (x, y), f"{n}² = {n * n}", 76, culoare, bold=True, ancora="lm")
        linie(d, (x, y + 90), (x + 420, y + 90), GRI_DESCHIS, 4)
    subsol(d, 2480, 3508)
    return img


# cartonașele pentru „Ștafeta Vargamūla”: întâi pătrate, apoi numere care nu ies exact, apoi corecturile
STAFETA = [3481, 6241, 8649, 4225, 5321, 6000, 9999, 3333, 1444, 2401]


def cartonase_stafeta():
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 1080, 580, 120, 40
    for k, n in enumerate(STAFETA):
        p = pasi(n)
        x = marg + (k % 2) * (lat + spatiu)
        y = 150 + (k // 2) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + 50, y + 60), f"{k + 1}", 44, GRI, bold=True, ancora="lm")
        eticheta = "corectură!" if p["corecturi"] else ("iese 10!" if p["zece"] else "")
        if eticheta:
            text(d, (x + lat - 50, y + 60), eticheta, 44, ROZ, bold=True, ancora="rm")
        text(d, (x + lat / 2, y + 185), f"√{n}", 140, MOV, bold=True)
        linie(d, (x + 60, y + 300), (x + lat - 60, y + 300), GRI_DESCHIS, 4)
        text(d, (x + lat / 2, y + 360), f"Rădăcina {p['rad']}, rest {p['rest']}", 52, TURCOAZ, bold=True)
        r1 = f"{p['fata']}: {p['a']}, rest {p['r']}; împarți la {p['imp']}"
        if p["zece"]:
            r2 = f"{p['w']} la {p['imp']} ar da 10: 9, rest {p['r0']}"
        else:
            r2 = f"{p['w']} la {p['imp']} dă {p['q0']}, rest {p['r0']}"
        fin = f"{p['r2'] * 10 + p['ultima']:02d} − {p['q'] ** 2} = {p['rest']}"
        if p["corecturi"]:
            r3 = f"{p['r0'] * 10 + p['ultima']:02d} − {p['q0'] ** 2} nu merge: {p['q']}, rest {p['r2']}; {fin}"
        else:
            r3 = fin
        for j, t in enumerate((r1, r2, r3)):
            text(d, (x + lat / 2, y + 430 + j * 50), t, 34, GRI)
    text(d, (1240, 3285), "Se decupează pe liniile gri. Jos, pentru profesor și pentru copilul care verifică:", 40, GRI)
    text(d, (1240, 3345), "rădăcina, restul și drumul pe pași.", 40, GRI)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "4.11 - "
    salveaza([patratul_lui_46()], IESIRE / (n + "1 De unde vine impartitorul, patratul lui 46"))
    salveaza([pe_pasi_2116()], IESIRE / (n + "2 Radacina lui 2116 pe pasi"))
    salveaza([corecturile()], IESIRE / (n + "3 Cele doua corecturi, 1444 si 2401"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, radacina oricarui numar"))
    salveaza([tabelul_patratelor()], IESIRE / (n + "5 Tabelul patratelor de la 1 la 31"))
    salveaza([cartonase_stafeta()], IESIRE / (n + "6 Cartonase pentru Stafeta Vargamula"))
    for k in FISA + [(s, "") for s in STAFETA]:
        p = pasi(k[0])
        print(k[0], "->", p["rad"], "rest", p["rest"], "corecturi", p["corecturi"], "zece", p["zece"])
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
