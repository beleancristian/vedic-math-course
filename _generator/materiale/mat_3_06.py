"""Materialele de printat pentru ghidul 3.06 - Puțin peste 100 (Divizor peste bază).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_06.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.06 - Putin peste 100/Materiale/`.

Așezarea e aceeași ca la 3.05 (decizia lui Cristian): divizorul în stânga și sub el surplusul, sus
deîmpărțitul cu bara înaintea ultimelor două cifre, la mijloc produsele pe coloane, jos câtul și restul.
O cifră negativă se desenează cu bară deasupra.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from desen import (A4_LAT, A4_PORT, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)
from concepte.c_3_05 import coloane
from concepte.c_3_06 import transpune

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.06 - Putin peste 100" / "Materiale")


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def cifra(d, xy, v, px, col, bold=True):
    """Scrie v centrat pe xy; dacă v e negativ, scrie |v| cu o bară deasupra."""
    t = str(abs(v))
    text(d, xy, t, px, col, bold=bold)
    if v < 0:
        w = lat_text(t, px, bold)
        y = xy[1] - px * 0.52
        linie(d, (xy[0] - w / 2 - 6, y), (xy[0] + w / 2 + 6, y), col, max(6, px * 0.07))


def asezare(d, x0, y0, divizor, sub, deimp, k, produse, rezultat, px=120, cw=200, rand=190,
            semn_sub=MOV, col_prod=ROZ, col_cat=MOV, col_rest=TURCOAZ):
    """Așezarea de la 3.05/3.06.

    sub: cifrele de sub divizor (negative = cu bară); deimp: cifrele deîmpărțitului; k: câte coloane are restul;
    produse: listă de (coloana de start, [valori], culoare sau None); rezultat: valorile de pe ultimul rând.
    Întoarce coordonatele utile (x-ul fiecărei coloane, y-ul rândului rezultatului).
    """
    stanga = x0 + 120
    xs = [x0 + 420 + i * cw for i in range(len(deimp))]
    y_sus = y0
    # divizorul și ce stă sub el
    text(d, (stanga, y_sus), str(divizor), px, MOV, bold=True)
    wsub = cw * 0.5
    for i, v in enumerate(sub):
        cifra(d, (stanga + (i - (len(sub) - 1) / 2) * wsub, y_sus + rand), v, px, semn_sub)
    # deîmpărțitul
    for x, c in zip(xs, deimp):
        cifra(d, (x, y_sus), c, px, MOV)
    # produsele
    for r, (start, vals, col) in enumerate(produse):
        for j, v in enumerate(vals):
            cifra(d, (xs[start + j], y_sus + (r + 1) * rand), v, px, col or col_prod)
    y_linie = y_sus + (len(produse) + 1) * rand - rand * 0.35
    y_rez = y_linie + rand * 0.75
    # liniile
    x_sep = x0 + 420 - cw * 0.62
    linie(d, (x_sep, y_sus - rand * 0.5), (x_sep, y_rez + rand * 0.45), MOV, 10)
    linie(d, (x_sep, y_linie), (xs[-1] + cw * 0.6, y_linie), MOV, 10)
    x_bara = (xs[len(deimp) - k - 1] + xs[len(deimp) - k]) / 2
    linie(d, (x_bara, y_sus - rand * 0.5), (x_bara, y_rez + rand * 0.45), ROZ, 10)
    for i, v in enumerate(rezultat):
        cifra(d, (xs[i], y_rez), v, px, col_cat if i < len(deimp) - k else col_rest)
    return xs, y_rez


def aceeasi_asezare():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Aceeași așezare, alt semn", 120, MOV, bold=True)
    text(d, (1754, 300), "Sub 100 adunăm produsele. Peste 100 le scădem.", 64, GRI)
    # stânga: 1234 ÷ 88, cu complementul (3.05)
    text(d, (870, 520), "1234 ÷ 88", 96, MOV, bold=True)
    text(d, (870, 630), "complementul 12, produsele se adună", 52, GRI)
    asezare(d, 250, 880, 88, [1, 2], [1, 2, 3, 4], 2,
            [(1, [1, 2], PORTOCALIU), (2, [3, 6], PORTOCALIU)], [1, 3, 8, 10], semn_sub=PORTOCALIU)
    text(d, (870, 1760), "13 rest 90, prea mult:", 60, GRI)
    text(d, (870, 1870), "14 rest 2", 96, MOV, bold=True)
    # dreapta: 1234 ÷ 112, cu surplusul (3.06)
    text(d, (2640, 520), "1234 ÷ 112", 96, MOV, bold=True)
    text(d, (2640, 630), "surplusul 12, cu bare: produsele se scad", 52, GRI)
    asezare(d, 2020, 880, 112, [-1, -2], [1, 2, 3, 4], 2,
            [(1, [-1, -2], ROZ), (2, [-1, -2], ROZ)], [1, 1, 0, 2], semn_sub=ROZ)
    text(d, (2640, 1760), "câtul în stânga barei, restul în dreapta:", 52, GRI)
    text(d, (2640, 1870), "11 rest 2", 96, MOV, bold=True)
    linie(d, (1754, 480), (1754, 1950), GRI_DESCHIS, 8)
    text(d, (1754, 2130), "Verificare: 14 × 88 + 2 = 1234 și 11 × 112 + 2 = 1234", 64, MOV)
    text(d, (1754, 2250), "Divizorul mai mic dă câtul mai mare.", 56, GRI)
    subsol(d, 3508, 2480)
    return img


def restul_negativ():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "1876 ÷ 112: când restul iese negativ", 120, MOV, bold=True)
    text(d, (1754, 300), "Un rest nu poate fi negativ. Înseamnă că am luat un 112 în plus.", 64, GRI)
    xs, y_rez = asezare(d, 250, 720, 112, [-1, -2], [1, 8, 7, 6], 2,
                        [(1, [-1, -2], ROZ), (2, [-8, -4], ROZ)], [1, 7, -3, 2], px=140, cw=230, rand=220,
                        semn_sub=ROZ)
    text(d, (xs[0] + 115, y_rez + 230), "cât brut", 52, GRI)
    text(d, (xs[2] + 115, y_rez + 230), "rest brut", 52, GRI)
    x, y = 1880, 640
    randuri = [
        ("1. Coloana a doua:", "8 − 1 = 7", MOV),
        ("2. Al doilea produs, cu minus:", "7 × 12 = 84", ROZ),
        ("3. Restul: −3 zeci și 2 unități", "−30 + 2 = −28", TURCOAZ),
        ("4. Am luat un 112 în plus. Câtul scade:", "17 − 1 = 16", MOV),
        ("5. Restul primește înapoi tot divizorul:", "−28 + 112 = 84", TURCOAZ),
    ]
    for mic, mare, col in randuri:
        text(d, (x, y), mic, 56, GRI, ancora="lm")
        text(d, (x, y + 100), mare, 96, col, bold=True, ancora="lm")
        y += 275
    text(d, (x, y + 30), "16 rest 84", 130, MOV, bold=True, ancora="lm")
    text(d, (1754, 2250), "Verificare: 16 × 112 + 84 = 1876", 64, MOV)
    subsol(d, 3508, 2480)
    return img


def bara_in_cat():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "12041 ÷ 112: cifră cu bară în cât", 120, MOV, bold=True)
    text(d, (1754, 300), "Nivelul greu. Minus ori minus dă plus.", 64, GRI)
    xs, y_rez = asezare(d, 180, 700, 112, [-1, -2], [1, 2, 0, 4, 1], 2,
                        [(1, [-1, -2], ROZ), (2, [-1, -2], ROZ), (3, [3, 6], VERDE)], [1, 1, -3, 5, 7],
                        px=130, cw=210, rand=205, semn_sub=ROZ)
    x, y = 1900, 620
    randuri = [
        ("1. Coloana a treia: 0 − 2 − 1", "iese −3, scris cu bară", MOV),
        ("2. Cifră cu bară ori surplusul cu bare:", "minus ori minus dă plus: 3 și 6", VERDE),
        ("3. Restul: 4 − 2 + 3 și 1 + 6", "5 și 7, adică 57", TURCOAZ),
        ("4. Câtul 1 1 și 3 cu bară se citește", "110 − 3 = 107", MOV),
    ]
    for mic, mare, col in randuri:
        text(d, (x, y), mic, 56, GRI, ancora="lm")
        text(d, (x, y + 100), mare, 84, col, bold=True, ancora="lm")
        y += 290
    text(d, (x, y + 40), "107 rest 57", 130, MOV, bold=True, ancora="lm")
    text(d, (1754, 2250), "Verificare: 107 × 112 + 57 = 12041", 64, MOV)
    subsol(d, 3508, 2480)
    return img


# Fișa copilului: primul e modelul, rezolvat. Divizori 101..112, câte 4 cifre la deîmpărțit.
FISA = [(1234, 112), (2695, 111), (1357, 104), (2427, 105), (3456, 109), (2472, 103)]


def celula(d, x0, y0, n, dv, model=False):
    lat, inalt = 1060, 840
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    px, cw, rand = 90, 150, 125
    stanga = x0 + 170
    xs = [x0 + 420 + i * cw for i in range(4)]
    ys = y0 + 110
    text(d, (stanga, ys), str(dv), px, MOV, bold=True)
    for x, c in zip(xs, str(n)):
        text(d, (x, ys), c, px, MOV, bold=True)
    # ghidajul coloanelor, subțire
    y_linie = ys + 2 * rand + 70
    y_rez = y_linie + 90
    for x in xs[1:] + [xs[-1] + cw]:
        linie(d, (x - cw / 2, ys + 70), (x - cw / 2, y_rez + 60), GRI_DESCHIS, 3)
    x_sep = xs[0] - cw * 0.75
    linie(d, (x_sep, ys - 70), (x_sep, y_rez + 60), MOV, 6)
    linie(d, (x_sep, y_linie), (xs[-1] + cw * 0.6, y_linie), MOV, 6)
    x_bara = (xs[1] + xs[2]) / 2
    linie(d, (x_bara, ys - 70), (x_bara, y_rez + 60), ROZ, 6)
    if not model:
        dreptunghi(d, (stanga - 110, ys + rand - 60), (stanga + 110, ys + rand + 60), GRI, None, 4, 18)
    text(d, (x0 + 60, y0 + inalt - 90), "Câtul ______   Restul ______", 58, MOV, ancora="lm")
    if model:
        cifra(d, (stanga - 42, ys + rand), -1, px, ROZ)
        cifra(d, (stanga + 42, ys + rand), -2, px, ROZ)
        for r, start in ((1, 1), (2, 2)):
            cifra(d, (xs[start], ys + r * rand), -1, px, ROZ)
            cifra(d, (xs[start + 1], ys + r * rand), -2, px, ROZ)
        for x, v, col in zip(xs, (1, 1, 0, 2), (MOV, MOV, TURCOAZ, TURCOAZ)):
            cifra(d, (x, y_rez), v, px, col)
        text(d, (x0 + 285, y0 + inalt - 95), "11", 64, MOV, bold=True)
        text(d, (x0 + 745, y0 + inalt - 95), "2", 64, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Puțin peste 100", 110, MOV, bold=True)
    text(d, (140, 320), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (140, 430), "1. În căsuța de sub divizor scrie cu cât trece divizorul de 100, cu bare, ca în model.", 44, MOV, ancora="lm")
    text(d, (140, 500), "2. Fiecare cifră a câtului ori surplusul, cu minus, începând din coloana următoare.", 44, MOV, ancora="lm")
    text(d, (140, 570), "3. Dacă restul iese negativ: câtul scade cu 1, restul primește tot divizorul.", 44, MOV, ancora="lm")
    for i, (n, dv) in enumerate(FISA):
        x0 = 140 + (i % 2) * 1140
        y0 = 700 + (i // 2) * 900
        celula(d, x0, y0, n, dv, model=(i == 0))
    subsol(d, 2480, 3508)
    return img


# Jocul „Oglinda”: același deîmpărțit, doi divizori în oglindă față de 100.
OGLINDA = [(1345, 88, 112), (2463, 89, 111), (4536, 91, 109), (4587, 92, 108), (3497, 93, 107),
           (4593, 94, 106), (6489, 95, 105), (7427, 96, 104), (2576, 97, 103), (5427, 94, 106)]


def cartonase_oglinda():
    img, d = pagina(A4_PORT)
    lat, inalt = 1050, 590
    for i, (n, a, b) in enumerate(OGLINDA):
        x = 150 + (i % 2) * (lat + 80)
        y = 170 + (i // 2) * (inalt + 60)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + 50, y + 60), str(i + 1), 44, GRI, ancora="lm")
        text(d, (x + lat / 2, y + 220), str(n), 190, MOV, bold=True)
        text(d, (x + lat * 0.27, y + 440), f"÷ {a}", 100, PORTOCALIU, bold=True)
        text(d, (x + lat * 0.73, y + 440), f"÷ {b}", 100, ROZ, bold=True)
        text(d, (x + lat * 0.27, y + 530), "adun", 44, GRI)
        text(d, (x + lat * 0.73, y + 530), "scad", 44, GRI)
    text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
    return img


def _valoare(parti):
    v = 0
    for x in parti:
        v = v * 10 + x
    return v


def verifica():
    """Tot ce e desenat trebuie să iasă cu metoda și să fie adevărat."""
    assert transpune(1234, 112) == ([1, 1], [0, 2], 11, 2)
    assert transpune(1876, 112) == ([1, 7], [-3, 2], 17, -28) and divmod(1876, 112) == (16, 84)
    assert transpune(12041, 112) == ([1, 1, -3], [5, 7], 107, 57) and divmod(12041, 112) == (107, 57)
    assert coloane(1234, 88, 2) == ([1, 3], [8, 10], [12, 36]) and divmod(1234, 88) == (14, 2)
    for n, dv in FISA:
        cat, rest, cb, rb = transpune(n, dv)
        assert all(0 <= v <= 9 for v in cat) and -dv <= rb < dv, (n, dv)
        assert divmod(n, dv) == ((cb, rb) if rb >= 0 else (cb - 1, rb + dv)), (n, dv)
    for n, a, b in OGLINDA:
        assert a + b == 200
        cat, rest, prod = coloane(n, a, 2)
        assert max(prod) < 100 and max(cat) <= 9 and 0 <= _valoare(rest) < 2 * a, (n, a)
        cat, rest, cb, rb = transpune(n, b)
        assert all(0 <= v <= 9 for v in cat) and -b <= rb < b, (n, b)
        assert n // a > n // b >= 11


if __name__ == "__main__":
    verifica()
    n = "3.06 - "
    salveaza([aceeasi_asezare()], IESIRE / (n + "1 Aceeasi asezare, alt semn"))
    salveaza([restul_negativ()], IESIRE / (n + "2 Restul negativ, 1876 impartit la 112"))
    salveaza([fisa_copilului()], IESIRE / (n + "3 Fisa copilului, putin peste 100"))
    salveaza([cartonase_oglinda()], IESIRE / (n + "4 Cartonase pentru jocul Oglinda"), png=False)
    salveaza([bara_in_cat()], IESIRE / (n + "5 Cifra cu bara in cat, 12041 impartit la 112"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
    for i, (n_, a, b) in enumerate(OGLINDA, 1):
        print(i, n_, a, divmod(n_, a), b, divmod(n_, b))
