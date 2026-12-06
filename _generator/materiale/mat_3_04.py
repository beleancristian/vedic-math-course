"""Materialele de printat pentru ghidul 3.04 - Împărțirea la 8, 7, 99 și 98.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_04.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.04 - Impartirea la 8, 7, 99 si 98/Materiale/`.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.04 - Impartirea la 8, 7, 99 si 98" / "Materiale")


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def sageata(d, a, b, col, grosime=10, varf=50):
    linie(d, a, b, col, grosime)
    ung = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - varf * math.cos(ung - 0.45), b[1] - varf * math.sin(ung - 0.45))
    p2 = (b[0] - varf * math.cos(ung + 0.45), b[1] - varf * math.sin(ung + 0.45))
    d.polygon([(b[0] * S, b[1] * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=col)


def asezare(d, x0, y0, divizor, compl, sus, bara, mijloc, jos, cw=260, rh=210, px=150, sageti=(), eticheta="×2"):
    """Așezarea în scris: divizorul și ce îi lipsește în stânga, deîmpărțitul sus, bara înaintea restului.

    sus: cifrele deîmpărțitului; bara: câte coloane stau în stânga barei;
    mijloc: rândurile din mijloc, fiecare cu câte un șir pe coloană ("" = gol);
    jos: sumele coloanelor; sageti: perechi (coloana din cât, (rândul, coloana) din mijloc).
    """
    n = len(sus)
    xl = x0 + 170                    # coloana divizorului
    xs = x0 + 360                    # linia verticală din stânga
    xc = [xs + cw / 2 + 40 + i * cw for i in range(n)]
    xb = xs + 40 + bara * cw         # bara restului
    xe = xs + 80 + n * cw
    ys = y0 + rh / 2
    ym = [y0 + rh * (1.5 + k) for k in range(len(mijloc))]
    yl = y0 + rh * (1 + len(mijloc)) + 20
    yj = yl + rh / 2 + 20
    text(d, (xl, ys), divizor, px, MOV, bold=True)
    text(d, (xl, ym[0]), compl, px * 0.85, ROZ, bold=True)
    text(d, (xl, ym[0] + px * 0.72), "lipsește", 40, GRI)
    linie(d, (xs, y0), (xs, yj + rh / 2), MOV, 10)
    linie(d, (xb, y0), (xb, yj + rh / 2), MOV, 10)
    linie(d, (xs, yl), (xe, yl), MOV, 10)
    for i, c in enumerate(sus):
        text(d, (xc[i], ys), c, px, MOV, bold=True)
    for k, rand in enumerate(mijloc):
        for i, c in enumerate(rand):
            if c:
                text(d, (xc[i], ym[k]), c, px * 0.85, ROZ, bold=True)
    for i, c in enumerate(jos):
        text(d, (xc[i], yj), c, px, MOV if i < bara else PORTOCALIU, bold=True)
    for col, (k, i) in sageti:
        a = (xc[col] + px * 0.25, yj - px * 0.45)
        b = (xc[i] - px * 0.3, ym[k] + px * 0.35)
        sageata(d, a, b, TURCOAZ, 9, 42)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        w = lat_text(eticheta, 52) / 2 + 16
        dreptunghi(d, (mx - w, my - 36), (mx + w, my + 36), ALB, ALB, 1, 14)
        text(d, (mx, my), eticheta, 52, TURCOAZ, bold=True)
    text(d, ((xs + xb) / 2, yj + rh / 2 + 60), "câtul", 50, GRI)
    text(d, ((xb + xe) / 2, yj + rh / 2 + 60), "restul", 50, GRI)
    return yj + rh / 2 + 60


def pasi(d, x, y, randuri, pas=265):
    for mic, mare, col in randuri:
        text(d, (x, y), mic, 56, GRI, ancora="lm")
        text(d, (x, y + 100), mare, 88, col, bold=True, ancora="lm")
        y += pas
    return y


def la_8():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "123 ÷ 8 în scris", 120, MOV, bold=True)
    text(d, (1754, 300), "Ca la 9, dar cifra câtului se dublează: lui 8 îi lipsesc 2 până la 10", 60, GRI)
    asezare(d, 180, 520, "8", "2", ["1", "2", "3"], 2, [["", "2", "8"]], ["1", "4", "11"],
            cw=330, rh=250, px=170, sageti=[(0, (0, 1)), (1, (0, 2))])
    text(d, (820, 1640), "11 trece de 8:", 70, PORTOCALIU, bold=True)
    text(d, (820, 1800), "15 rest 3", 170, MOV, bold=True)
    pasi(d, 1900, 560, [
        ("1. Prima cifră coboară în cât:", "1", MOV),
        ("2. Dublezi și aduni:", "1 × 2 = 2;  2 + 2 = 4", ROZ),
        ("3. Dublezi și aduni:", "4 × 2 = 8;  3 + 8 = 11", ROZ),
        ("4. Restul 11 trece de 8, mai încape un 8:", "14 + 1 = 15;  11 − 8 = 3", PORTOCALIU),
    ])
    text(d, (1900, 1700), "Verificare: 15 × 8 + 3 = 123", 72, TURCOAZ, bold=True, ancora="lm")
    text(d, (1754, 2230), "La 9 copiai.  La 8 dublezi.  La 7 triplezi.", 76, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def la_99():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "2413 ÷ 99: baza are două zerouri", 120, MOV, bold=True)
    text(d, (1754, 300), "Lui 99 îi lipsește 1 până la 100: se scrie 01, pe două coloane", 60, GRI)
    asezare(d, 140, 480, "99", "01", ["2", "4", "1", "3"], 2,
            [["", "0", "2", ""], ["", "", "0", "4"]], ["2", "4", "3", "7"],
            cw=250, rh=220, px=150, sageti=[(0, (0, 1)), (1, (1, 2))], eticheta="×01")
    pasi(d, 1900, 520, [
        ("1. 2 coboară în cât.", "2", MOV),
        ("2. 2 × 01 = 02, scris pe două coloane:", "0 sub 4,  2 sub 1", ROZ),
        ("3. A doua coloană: 4 + 0 = 4.", "4 × 01 = 04:  0 sub 1,  4 sub 3", ROZ),
        ("4. Coloanele restului:", "1 + 2 + 0 = 3;  3 + 4 = 7", PORTOCALIU),
    ], pas=255)
    dreptunghi(d, (1860, 1560), (3380, 2200), TURCOAZ, None, 8, 36)
    text(d, (1920, 1640), "Din cap, pe perechi:", 60, TURCOAZ, bold=True, ancora="lm")
    perechi(d, 1920, 1720, "24", "13")
    text(d, (2600, 1760), "câtul 24", 72, MOV, bold=True, ancora="lm")
    text(d, (2600, 1880), "restul 13 + 24 = 37", 72, PORTOCALIU, bold=True, ancora="lm")
    text(d, (1920, 2110), "Verificare: 24 × 99 + 37 = 2413", 56, TURCOAZ, ancora="lm")
    text(d, (700, 1780), "24 rest 37", 150, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def perechi(d, x, y, st, dr, px=150):
    """Numărul de patru cifre în două căsuțe: prima pereche (câtul) și a doua (partea de rest)."""
    w, h = 300, 210
    dreptunghi(d, (x, y), (x + w, y + h), MOV, None, 8, 26)
    dreptunghi(d, (x + w + 30, y), (x + 2 * w + 30, y + h), PORTOCALIU, None, 8, 26)
    text(d, (x + w / 2, y + h / 2), st, px, MOV, bold=True)
    text(d, (x + 1.5 * w + 30, y + h / 2), dr, px, PORTOCALIU, bold=True)
    text(d, (x + w / 2, y + h + 55), "câtul", 46, GRI)
    text(d, (x + 1.5 * w + 30, y + h + 55), "la rest", 46, GRI)


def la_98():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "La 98: dublezi prima pereche", 120, MOV, bold=True)
    text(d, (1754, 300), "Lui 98 îi lipsesc 2 până la 100. Restul: a doua pereche plus dublul primei.", 60, GRI)
    # exemplul 1
    text(d, (200, 560), "1234 ÷ 98", 110, MOV, bold=True, ancora="lm")
    perechi(d, 200, 680, "12", "34")
    x = 1150
    text(d, (x, 720), "câtul 12", 88, MOV, bold=True, ancora="lm")
    text(d, (x, 860), "restul 34 + 2 × 12 = 34 + 24 = 58", 88, PORTOCALIU, bold=True, ancora="lm")
    text(d, (x, 990), "12 rest 58", 110, MOV, bold=True, ancora="lm")
    linie(d, (200, 1180), (3300, 1180), GRI_DESCHIS, 8)
    # exemplul 2, cu corectare
    text(d, (200, 1340), "2879 ÷ 98", 110, MOV, bold=True, ancora="lm")
    perechi(d, 200, 1460, "28", "79")
    text(d, (x, 1470), "câtul 28, restul 79 + 56 = 135", 88, PORTOCALIU, bold=True, ancora="lm")
    text(d, (x, 1610), "135 trece de 98:", 70, ROZ, bold=True, ancora="lm")
    text(d, (x, 1730), "câtul 28 + 1 = 29;  restul 135 − 98 = 37", 80, ROZ, bold=True, ancora="lm")
    text(d, (x, 1880), "29 rest 37", 110, MOV, bold=True, ancora="lm")
    text(d, (1754, 2200), "Restul e mereu mai mic decât divizorul.", 76, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


# Fișa copilului. La 8: numere de trei cifre fără transport în cât (b + 2a cel mult 9).
FISA_8 = [123, 234, 141, 312, 205, 113]
FISA_99 = [(3142, 99), (5203, 99), (1726, 99), (4050, 99), (2136, 98), (3265, 98)]


def metoda_8(n):
    """Ce scrie copilul la n ÷ 8: rândul din mijloc, sumele de jos, rezultatul corectat."""
    a, b, c = n // 100, n // 10 % 10, n % 10
    q2 = b + 2 * a
    r = c + 2 * q2
    q, rest = a * 10 + q2 + r // 8, r % 8
    assert q2 <= 9 and q * 8 + rest == n, n
    return [str(2 * a), str(2 * q2)], [str(a), str(q2), str(r)], q, rest


def celula_8(d, x0, y0, n, model=False):
    lat, inalt = 720, 860
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV if model else GRI, None, 8 if model else 5, 30)
    mij, jos, q, rest = metoda_8(n)
    cw, rh = 150, 150
    xs = x0 + 150
    xb = xs + 20 + 2 * cw
    xc = [xs + 95, xs + 245, xb + 95]
    ys, ym, yl, yj = y0 + 110, y0 + 260, y0 + 350, y0 + 450
    text(d, (x0 + 80, ys), "8", 90, MOV, bold=True)
    text(d, (x0 + 80, ym), "2", 76, MOV, bold=True)
    linie(d, (xs, y0 + 40), (xs, yj + 80), MOV, 5)
    linie(d, (xb, y0 + 40), (xb, yj + 80), MOV, 5)
    linie(d, (xs, yl), (xb + 200, yl), MOV, 5)
    for i, c in enumerate(str(n)):
        text(d, (xc[i], ys), c, 90, MOV, bold=True)
    for i in (1, 2):
        dreptunghi(d, (xc[i] - 58, ym - 58), (xc[i] + 58, ym + 58), GRI, None, 4, 14)
    for i in (0, 1, 2):
        w = 62 if i < 2 else 76
        dreptunghi(d, (xc[i] - w, yj - 62), (xc[i] + w, yj + 62), GRI, None, 4, 14)
    text(d, (x0 + 40, y0 + 650), "=", 80, MOV, bold=True, ancora="lm")
    dreptunghi(d, (x0 + 120, y0 + 590), (x0 + 330, y0 + 710), GRI, None, 4, 14)
    text(d, (x0 + 445, y0 + 650), "rest", 56, MOV, ancora="mm")
    dreptunghi(d, (x0 + 540, y0 + 590), (x0 + 680, y0 + 710), GRI, None, 4, 14)
    text(d, (x0 + 360, y0 + 785), "Verific: cât × 8 + rest", 40, GRI)
    if model:
        for i, c in zip((1, 2), mij):
            text(d, (xc[i], ym), c, 76, ROZ, bold=True)
        for i, c in enumerate(jos):
            text(d, (xc[i], yj), c, 80, MOV, bold=True)
        text(d, (x0 + 225, y0 + 650), str(q), 80, MOV, bold=True)
        text(d, (x0 + 610, y0 + 650), str(rest), 80, MOV, bold=True)
        text(d, (x0 + 10, y0 - 40), "Model:", 44, MOV, bold=True, ancora="lm")


def rand_pereche(d, x0, y, n, div):
    """Un rând din partea a doua a fișei: n ÷ 99 sau n ÷ 98, pe perechi."""
    text(d, (x0, y), f"{n} ÷ {div}", 64, MOV, bold=True, ancora="lm")
    x = x0 + 470
    text(d, (x, y), "câtul", 48, MOV, ancora="lm")
    dreptunghi(d, (x + 150, y - 50), (x + 310, y + 50), GRI, None, 4, 14)
    x += 370
    text(d, (x, y), "restul", 48, MOV, ancora="lm")
    x += 170
    dreptunghi(d, (x, y - 50), (x + 160, y + 50), GRI, None, 4, 14)
    text(d, (x + 205, y), "+" if div == 99 else "+ 2 ×", 48, MOV, ancora="lm")
    x += 250 if div == 99 else 360
    dreptunghi(d, (x, y - 50), (x + 160, y + 50), GRI, None, 4, 14)
    text(d, (x + 200, y), "=", 48, MOV, ancora="lm")
    dreptunghi(d, (x + 250, y - 50), (x + 450, y + 50), GRI, None, 4, 14)


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Împart la 8, 99 și 98", 106, MOV, bold=True)
    text(d, (140, 310), "Numele: ______________________", 58, MOV, ancora="lm")
    text(d, (140, 420), "1. La 8: prima cifră coboară. Apoi dublezi cifra din cât, o scrii în coloana", 44, MOV, ancora="lm")
    text(d, (140, 480), "următoare și aduni. Dacă restul e 8 sau mai mare, îl micșorezi cu tabla lui 8.", 44, MOV, ancora="lm")
    for i, n in enumerate(FISA_8):
        x0 = 140 + (i % 3) * 760
        y0 = 590 + (i // 3) * 900
        celula_8(d, x0, y0, n, model=(i == 0))
    y = 2440
    text(d, (140, y), "2. La 99 și 98, pe perechi: câtul e prima pereche. Restul e a doua pereche", 44, MOV, ancora="lm")
    text(d, (140, y + 60), "plus prima (la 99) sau plus dublul primei (la 98). Rezultatul: ___ rest ___.", 44, MOV, ancora="lm")
    for k, (n, div) in enumerate(FISA_99):
        rand_pereche(d, 160, y + 180 + k * 118, n, div)
    text(d, (2150, y + 180 + 5 * 118), "trece de 98!", 40, PORTOCALIU, bold=True)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    for n in FISA_8:
        mij, jos, q, rest = metoda_8(n)
        print(f"{n} ÷ 8: mijloc {mij}, jos {jos} -> {q} rest {rest}")
    for n, div in FISA_99:
        ab, cd = divmod(n, 100)
        brut = cd + (100 - div) * ab
        q, rest = ab + brut // div, brut % div
        assert q * div + rest == n, n
        print(f"{n} ÷ {div}: câtul {ab}, restul brut {brut} -> {q} rest {rest}")
    for n in (132, 214, 301, 142, 403, 221):  # rundele din jocul „Dublează și dă mai departe”
        a, b, c = n // 100, n // 10 % 10, n % 10
        q2, r = b + 2 * a, c + 2 * (b + 2 * a)
        q, rest = a * 10 + q2 + r // 8, r % 8
        assert q2 <= 9 and q * 8 + rest == n, n
        print(f"tren {n}: {a}, {q2}, {r} -> {q} rest {rest}")
    n = "3.04 - "
    salveaza([la_8()], IESIRE / (n + "1 123 impartit la 8 in scris"))
    salveaza([la_99()], IESIRE / (n + "2 2413 impartit la 99"))
    salveaza([la_98()], IESIRE / (n + "3 La 98, dublezi prima pereche"))
    salveaza([fisa_copilului()], IESIRE / (n + "4 Fisa copilului, impart la 8, 99 si 98"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
