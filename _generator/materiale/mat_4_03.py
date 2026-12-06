"""Materialele de printat pentru ghidul 4.03 - Zecimalele care se repetă.

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_03.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.03 - Zecimalele care se repeta/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   cerc, dreptunghi, linie, pagina, punct_pe_cerc, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.03 - Zecimalele care se repeta" / "Materiale")

ROATA = [1, 4, 2, 8, 5, 7]


def periodica(n, d):
    """n/d scris cu perioada în paranteză, prin împărțire lungă (0,(142857))."""
    q, r = divmod(n, d)
    vazute, cifre = {}, []
    while r and r not in vazute:
        vazute[r] = len(cifre)
        r *= 10
        cifre.append(r // d)
        r %= d
    s = "".join(map(str, cifre))
    if not r:
        return f"{q},{s}"
    i = vazute[r]
    return f"{q},{s[:i]}({s[i:]})"


def ekadhika(n, cheie, pasi):
    """Pașii împărțirii de la stânga: (deîmpărțit, cifră, rest) pentru fiecare cifră."""
    pas, d = [], n
    for _ in range(pasi):
        c, r = divmod(d, cheie)
        pas.append((d, c, r))
        d = r * 10 + c
    return pas


def sageata(d, a, b, col, gros=10, cap=34):
    linie(d, a, b, col, gros)
    import math
    ux, uy = b[0] - a[0], b[1] - a[1]
    l = math.hypot(ux, uy)
    ux, uy = ux / l, uy / l
    p1 = (b[0] - cap * ux + cap * 0.6 * uy, b[1] - cap * uy - cap * 0.6 * ux)
    p2 = (b[0] - cap * ux - cap * 0.6 * uy, b[1] - cap * uy + cap * 0.6 * ux)
    d.polygon([(b[0] * S, b[1] * S), (p1[0] * S, p1[1] * S), (p2[0] * S, p2[1] * S)], fill=col)


def tiparele():
    img, d = pagina(A4_LAT)
    text(d, (1754, 180), "Tiparele lui 9, 99 și 11", 120, MOV, bold=True)
    text(d, (1754, 310), "Paranteza înseamnă: cifrele din ea se repetă la nesfârșit", 60, GRI)
    coloane = [
        (620, "Numitorul 9", TURCOAZ, ["1/9 = 0,(1)", "5/9 = 0,(5)", "8/9 = 0,(8)", "1/3 = 3/9 = 0,(3)"],
         ["se repetă numărătorul"]),
        (1754, "Numitorul 99", PORTOCALIU, ["1/99 = 0,(01)", "47/99 = 0,(47)", "5/99 = 0,(05)", "98/99 = 0,(98)"],
         ["se repetă numărătorul,", "scris cu două cifre"]),
        (2888, "Numitorul 11", ROZ, ["1/11 = 0,(09)", "2/11 = 0,(18)", "3/11 = 0,(27)", "7/11 = 0,(63)"],
         ["se repetă numărătorul", "înmulțit cu 9: 9 × 7 = 63"]),
    ]
    for x, titlu, col, randuri, nota in coloane:
        dreptunghi(d, (x - 520, 450), (x + 520, 2050), col, None, 10, 40)
        dreptunghi(d, (x - 520, 450), (x + 520, 640), col, col, 10, 40)
        d.rectangle([(x - 515) * S, 600 * S, (x + 515) * S, 640 * S], fill=col)
        text(d, (x, 545), titlu, 80, ALB, bold=True)
        y = 800
        for t in randuri:
            text(d, (x, y), t, 84 if len(t) < 16 else 74, MOV, bold=True)
            y += 230
        y += 20
        for t in nota:
            text(d, (x, y), t, 54, col, bold=True)
            y += 80
    text(d, (1754, 2200), "0,(3) înseamnă 0,333333... și tot așa, fără sfârșit.", 70, MOV, bold=True)
    subsol(d, 3508, 2480)
    return img


def roata_lui_7():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Roata lui 7", 120, MOV, bold=True)
    text(d, (1754, 300), "Aceleași șase cifre, în aceeași ordine. Se schimbă doar locul de pornire.", 60, GRI)
    c, r = (1080, 1330), 620
    cerc(d, c, r, GRI_DESCHIS, grosime=12)
    # săgeți mici pe cerc, în sensul acelor de ceasornic
    import math
    for k in range(6):
        u = math.radians(-90 + 60 * k + 30)
        a = (c[0] + r * math.cos(u - 0.05), c[1] + r * math.sin(u - 0.05))
        b = (c[0] + r * math.cos(u + 0.05), c[1] + r * math.sin(u + 0.05))
        sageata(d, a, b, GRI, 10, 44)
    fractie = {1: "1/7", 2: "2/7", 4: "3/7", 5: "4/7", 7: "5/7", 8: "6/7"}
    for k, cifra in enumerate(ROATA):
        p = punct_pe_cerc(c, r, k, 6)
        cerc(d, p, 120, MOV, MOV, 4)
        text(d, p, str(cifra), 150, ALB, bold=True)
        e = punct_pe_cerc(c, r + 250, k, 6)
        text(d, e, fractie[cifra], 76, ROZ, bold=True)
    x = 2080
    text(d, (x, 620), "De unde pornești:", 76, MOV, bold=True, ancora="lm")
    y = 800
    for k in range(1, 7):
        v = periodica(k, 7)
        text(d, (x, y), f"{k}/7", 84, ROZ, bold=True, ancora="lm")
        text(d, (x + 250, y), f"= {v}", 84, MOV, bold=True, ancora="lm")
        y += 150
    text(d, (x, y + 60), "Prima cifră: la 3/7, 30 la 7 dă 4.", 60, TURCOAZ, bold=True, ancora="lm")
    text(d, (x, y + 160), "Pornirile, în ordine: 1, 2, 4, 5, 7, 8.", 60, TURCOAZ, bold=True, ancora="lm")
    subsol(d, 3508, 2480)
    return img


def unu_pe_19():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "1/19 cu cheia 2", 120, MOV, bold=True)
    text(d, (1754, 300), "19 + 1 = 20, adică 2 zeci. Cheia lui 19 e 2: toată împărțirea se face la 2.", 60, GRI)
    pasi = ekadhika(1, 2, 6)
    x0, pas_x = 900, 380
    y_dv, y_c, y_r = 820, 1230, 1560
    text(d, (250, y_dv), "împart", 60, ROZ, bold=True, ancora="lm")
    text(d, (250, y_c), "scriu", 60, MOV, bold=True, ancora="lm")
    text(d, (250, y_r), "rest", 60, PORTOCALIU, bold=True, ancora="lm")
    text(d, (x0 - 260, y_c), "0,", 200, MOV, bold=True)
    for i, (dv, cifra, rest) in enumerate(pasi):
        x = x0 + i * pas_x
        dreptunghi(d, (x - 150, y_dv - 110), (x + 150, y_dv + 110), ROZ, None, 6, 30)
        if i == 0:
            text(d, (x, y_dv), str(dv), 120, ROZ, bold=True)
        else:
            r_ant, c_ant = pasi[i - 1][2], pasi[i - 1][1]
            text(d, (x - 38, y_dv), str(r_ant), 120, PORTOCALIU, bold=True)
            text(d, (x + 38, y_dv), str(c_ant), 120, MOV, bold=True)
        text(d, (x, y_c), str(cifra), 200, MOV, bold=True)
        text(d, (x, y_r), str(rest), 90, PORTOCALIU, bold=True)
        if i < len(pasi) - 1:
            sageata(d, (x + 70, y_c - 120), (x + pas_x - 20, y_dv + 130), MOV, 8, 36)
            sageata(d, (x + 60, y_r - 60), (x + pas_x - 70, y_dv + 130), PORTOCALIU, 8, 36)
    text(d, (x0 + 6 * pas_x - 60, y_c), "...", 160, GRI, bold=True)
    text(d, (1754, 1880), "Restul se pune în fața cifrei pe care tocmai ai scris-o.", 76, MOV, bold=True)
    text(d, (1754, 2010), "Nu adaugi zerouri, ca la școală.", 64, GRI)
    text(d, (1754, 2200), "1/19 ≈ 0,052631", 110, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def perioada_lui_19():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Toată perioada lui 1/19", 120, MOV, bold=True)
    text(d, (1754, 300), "La pasul 10 împarți 18, adică 19 fără 1: ai ajuns la jumătate.", 60, GRI)
    pasi = ekadhika(1, 2, 9)
    prima = [c for _, c, _ in pasi]
    a_doua = [9 - c for c in prima]
    x0, px = 720, 250
    text(d, (250, 760), "împart", 48, ROZ, bold=True, ancora="lm")
    text(d, (250, 900), "prima", 56, MOV, bold=True, ancora="lm")
    text(d, (250, 970), "jumătate", 56, MOV, bold=True, ancora="lm")
    text(d, (250, 1330), "perechile", 56, TURCOAZ, bold=True, ancora="lm")
    text(d, (250, 1400), "din 9", 56, TURCOAZ, bold=True, ancora="lm")
    for i in range(9):
        x = x0 + i * px
        text(d, (x, 760), str(pasi[i][0]), 64, ROZ, bold=True)
        dreptunghi(d, (x - 100, 850), (x + 100, 1030), MOV, None, 6, 24)
        text(d, (x, 940), str(prima[i]), 130, MOV, bold=True)
        text(d, (x, 1135), "+", 70, GRI, bold=True)
        dreptunghi(d, (x - 100, 1270), (x + 100, 1450), TURCOAZ, None, 6, 24)
        text(d, (x, 1360), str(a_doua[i]), 130, TURCOAZ, bold=True)
        text(d, (x, 1540), "= 9", 50, GRI, bold=True)
    xj = x0 + 9 * px + 60
    dreptunghi(d, (xj - 40, 680), (xj + 260, 840), ROZ, ROZ, 6, 30)
    text(d, (xj + 110, 760), "18", 80, ALB, bold=True)
    text(d, (xj + 110, 940), "jumătate!", 56, ROZ, bold=True)
    per = periodica(1, 19)
    text(d, (1754, 1800), f"1/19 = {per}", 104, MOV, bold=True)
    text(d, (1754, 1950), "18 cifre, apoi se repetă. Primele 9 le împarți, celelalte 9 le scrii din cap.", 60, GRI)
    text(d, (1754, 2150), "Verificare: 052631578 + 947368421 = 999999999", 70, TURCOAZ, bold=True)
    subsol(d, 3508, 2480)
    return img


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 190), "Șirul lui 19", 110, MOV, bold=True)
    text(d, (160, 330), "Numele: ______________________", 60, MOV, ancora="lm")
    text(d, (160, 450), "Împart la cheie. Scriu cifra și restul.", 56, MOV, ancora="lm")
    text(d, (160, 530), "Restul îl pun în fața cifrei scrise: așa fac următorul număr de împărțit.", 50, MOV, ancora="lm")
    exercitii = [("1/19", "cheia 2", True), ("7/19", "cheia 2", False), ("1/29", "cheia 3", False),
                 ("___/19", "cheia 2", False), ("___/29", "cheia 3", False)]
    y = 680
    bl, bh, pas = 240, 112, 270
    x0 = 700
    for fr, cheie, exemplu in exercitii:
        text(d, (160, y), fr, 70, MOV, bold=True, ancora="lm")
        text(d, (160, y + 90), cheie, 50, GRI, bold=True, ancora="lm")
        for j, (et, col) in enumerate((("împart", ROZ), ("scriu", MOV), ("rest", PORTOCALIU))):
            yy = y - 30 + j * (bh + 16)
            text(d, (x0 - 40, yy + bh / 2), et, 44, col, bold=True, ancora="rm")
            for i in range(6):
                x = x0 + i * pas
                dreptunghi(d, (x, yy), (x + bl, yy + bh), col if j == 1 else GRI, None, 5, 20)
            if j == 1:
                text(d, (x0 + 6 * pas + 20, yy + bh / 2), "...", 60, GRI, bold=True, ancora="lm")
        if exemplu:
            text(d, (x0 + bl / 2, y - 30 + bh / 2), "1", 72, ROZ, bold=True)
        text(d, (x0 - 280, y - 30 + bh + 16 + bh / 2), "0,", 90, MOV, bold=True)
        y += 3 * (bh + 16) + 150
    text(d, (1240, 3350), "Verifică: 1/19 e puțin peste 1/20, adică puțin peste 0,05.", 50, GRI, bold=True)
    subsol(d, 2480, 3508)
    return img


def cartonase_roata():
    """20 de cartonașe: cele 6 cifre ale roții (mov) și 14 fracții cu 7 (roz)."""
    img, d = pagina(A4_PORT)
    fractii = [f"{k}/7" for k in range(1, 7)] + [f"{k}/7" for k in (9, 12, 17, 20, 25, 29, 38, 44)]
    toate = [(str(c), 300, MOV) for c in ROATA] + [(f, 170, ROZ) for f in fractii]
    lat, inalt, marg, spatiu = 530, 610, 120, 40
    for i, (t, px, col) in enumerate(toate):
        x = marg + (i % 4) * (lat + spatiu)
        y = 180 + (i // 4) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        text(d, (x + lat / 2, y + inalt / 2 - 20), t, px, col, bold=True)
        linie(d, (x + lat * 0.3, y + inalt / 2 + px * 0.42 + 10), (x + lat * 0.7, y + inalt / 2 + px * 0.42 + 10), col, 14)
        text(d, (x + 50, y + 60), "roata" if col == MOV else "fracția", 36, GRI, ancora="lm")
    text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
    return img, fractii


if __name__ == "__main__":
    n = "4.03 - "
    salveaza([tiparele()], IESIRE / (n + "1 Tiparele lui 9, 99 si 11"))
    salveaza([roata_lui_7()], IESIRE / (n + "2 Roata lui 7"))
    salveaza([unu_pe_19()], IESIRE / (n + "3 Unu pe 19 cu cheia 2"))
    salveaza([perioada_lui_19()], IESIRE / (n + "4 Toata perioada lui 1 pe 19"))
    salveaza([fisa_copilului()], IESIRE / (n + "5 Fisa copilului, sirul lui 19"))
    pag, fractii = cartonase_roata()
    salveaza([pag], IESIRE / (n + "6 Cartonase pentru jocul Roata lui 7"), png=False)
    for f in fractii:
        k = int(f.split("/")[0])
        print(f, "=", periodica(k, 7))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
