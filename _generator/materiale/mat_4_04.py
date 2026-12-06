"""Materialele de printat pentru ghidul 4.04 - Fracția ajutătoare (fracțiile auxiliare).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_4_04.py``.
Scrie în `Ghiduri de predare/Treapta 4/4.04 - Fractia ajutatoare/Materiale/`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 4"
          / "4.04 - Fractia ajutatoare" / "Materiale")

# Cartonașele jocului „Vama numitorilor”: 20, câte 4 de copil într-o grupă de 5.
CARTONASE = [(7, 39), (3, 49), (5, 59), (2, 69), (4, 79), (1, 89),
             (1, 21), (4, 31), (3, 41), (7, 51), (2, 31),
             (1, 13), (2, 7), (5, 23), (4, 13), (1, 7),
             (3, 8), (7, 12), (9, 40), (5, 6)]


def pasi(k, d, n):
    """Pașii fracției ajutătoare: (deîmpărțit, cifra, restul, perechea până la 9 sau None). d se termină în 9 sau în 1."""
    tip1 = d % 10 == 9
    e = (d + 1) // 10 if tip1 else (d - 1) // 10
    x = k if tip1 else k - 1
    out = []
    for _ in range(n):
        c, r = divmod(x, e)
        out.append((x, c, r, None if tip1 else 9 - c))
        x = 10 * r + (c if tip1 else 9 - c)
    return e, out


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def fractie(d, x, y, sus, jos, px, col=MOV, gros=12):
    """O fracție scrisă pe două rânduri, cu linia de fracție la înălțimea y."""
    w = max(lat_text(sus, px), lat_text(jos, px)) + px * 0.3
    text(d, (x, y - px * 0.62), sus, px, col, bold=True)
    linie(d, (x - w / 2, y), (x + w / 2, y), col, gros)
    text(d, (x, y + px * 0.62), jos, px, col, bold=True)


def sageata(d, a, b, col, gros=14, varf=50):
    linie(d, a, (b[0] - varf, b[1]), col, gros)
    d.polygon([((b[0] - varf) * S, (b[1] - varf * 0.7) * S), (b[0] * S, b[1] * S),
               ((b[0] - varf) * S, (b[1] + varf * 0.7) * S)], fill=col)


# ---------------------------------------------------------------- 1. cum citești fracția ajutătoare

def cum_citesti():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Cum citești fracția ajutătoare", 120, MOV, bold=True)
    text(d, (1754, 300), "E o rețetă: îți spune cu ce pornești și la cât împarți.", 64, GRI)
    for xc, (k, dd, sus) in zip((900, 2608), ((7, 39, "0,7"), (46, 49, "4,6"))):
        e = (dd + 1) // 10
        fractie(d, xc - 380, 720, str(k), str(dd), 150)
        sageata(d, (xc - 170, 720), (xc + 90, 720), GRI)
        fractie(d, xc + 330, 720, sus, str(e), 150, ROZ)
        dreptunghi(d, (xc - 700, 1040), (xc + 700, 1690), GRI_DESCHIS, None, 6, 40)
        text(d, (xc - 640, 1150), f"Pornești cu {k}.", 76, MOV, bold=True, ancora="lm")
        text(d, (xc - 640, 1260), "Tot numărătorul, fără virgulă.", 50, GRI, ancora="lm")
        text(d, (xc - 640, 1400), f"Împarți la {e}.", 76, MOV, bold=True, ancora="lm")
        text(d, (xc - 640, 1510), f"{dd} + 1 = {dd + 1}, adică {e} zeci.", 50, GRI, ancora="lm")
        text(d, (xc - 640, 1620), "Virgula: prima cifră care iese e prima zecimală.", 50, GRI, ancora="lm")
    dreptunghi(d, (300, 1830), (3208, 2270), ROZ, None, 10, 40)
    text(d, (1754, 1960), "Fracția ajutătoare nu e răspunsul.", 84, ROZ, bold=True)
    text(d, (1754, 2090), "0,7 împărțit la 4 dă 0,175.   7/39 dă 0,1794...", 62, MOV)
    text(d, (1754, 2190), "Se despart de la a treia cifră.", 54, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 2 și 3. pas cu pas

def pas_cu_pas(k, dd, n, titlu, sub, nota):
    """Tabelul pașilor: deîmpărțitul (restul și cifra colorate), împărțirea, cifra, restul, perechea (la tipul 2)."""
    tip1 = dd % 10 == 9
    e, out = pasi(k, dd, n)
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), titlu, 120, MOV, bold=True)
    text(d, (1754, 290), sub, 60, GRI)
    if tip1:
        col = [240, 1250, 2260, 3268]
        capete = ["împart", f"la {e} dă", "restul"]
    else:
        col = [240, 997, 1754, 2511, 3268]
        capete = ["împart", f"la {e} dă", "restul", "perechea până la 9"]
    y0, h = 400, 205
    for i, c in enumerate(capete):
        if c:
            text(d, ((col[i] + col[i + 1]) / 2, y0), c, 52, GRI, bold=True)
    linie(d, (col[0], y0 + 60), (col[-1], y0 + 60), GRI, 4)
    urmator = ROZ
    for j, (x, c, r, p) in enumerate(out):
        y = y0 + 170 + j * h
        cx = (col[0] + col[1]) / 2
        s = str(x)
        if j == 0:
            text(d, (cx, y), s, 110, MOV, bold=True)
            text(d, (cx, y + 88), "pornesc", 40, GRI)
        else:
            # restul de dinainte (roz) lipit în fața cifrei sau a perechii (turcoaz / verde)
            rest_ant, cif_ant = divmod(x, 10)
            a, b = str(rest_ant), str(cif_ant)
            wa, wb = lat_text(a, 110), lat_text(b, 110)
            x0 = cx - (wa + wb) / 2
            text(d, (x0, y), a, 110, urmator, bold=True, ancora="lm")
            text(d, (x0 + wa, y), b, 110, TURCOAZ if tip1 else VERDE, bold=True, ancora="lm")
            if j == 1:
                text(d, (cx, y + 88), f"rest {a} + {'cifra' if tip1 else 'perechea'} {b}", 38, GRI)
        text(d, ((col[1] + col[2]) / 2, y), str(c), 110, TURCOAZ, bold=True)
        text(d, ((col[2] + col[3]) / 2, y), str(r), 90, ROZ, bold=True)
        if not tip1:
            text(d, ((col[3] + col[4]) / 2, y), f"{c} → {p}", 90, VERDE, bold=True)
        if j < n - 1:
            linie(d, (col[0], y + h / 2 + 8), (col[-1], y + h / 2 + 8), GRI_DESCHIS, 3)
    # rezultatul, dedesubt
    cifre = "".join(str(c) for _, c, _, _ in out)
    dreptunghi(d, (240, 1760), (3268, 2300), MOV, None, 8, 40)
    text(d, (340, 1880), "Cifrele scrise, în ordine:", 60, GRI, ancora="lm")
    text(d, (1300, 1880), "0," + cifre, 120, MOV, bold=True, ancora="lm")
    for i, t in enumerate(nota):
        text(d, (340, 2060 + i * 110), t, 60, ROZ if i == 0 else MOV, bold=i == 0, ancora="lm")
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 4. în ce se termină numitorul

def in_ce_se_termina():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "În ce se termină numitorul?", 120, MOV, bold=True)
    randuri = [
        ("9", MOV, "Adaug 1: 39 + 1 = 40, deci împart la 4.", "Pornesc cu numărătorul.", "7/39: pornesc cu 7"),
        ("1", VERDE, "Tai 1-ul: 41 devine 4, deci împart la 4.", "Numărătorul minus 1. Restul merge în fața perechii până la 9.",
         "10/41: pornesc cu 9"),
        ("3", TURCOAZ, "Înmulțesc sus și jos cu 3, ca să se termine în 9.", "Apoi ca la 9.", "1/13 = 3/39"),
        ("7", PORTOCALIU, "Înmulțesc sus și jos cu 7, ca să se termine în 9.", "Apoi ca la 9.", "3/7 = 21/49"),
        ("0, 2, 4, 5, 6, 8", ROZ, "Nu trece pe aici.", "Împărțire obișnuită.", "7/12   3/40"),
    ]
    y0, h = 330, 405
    for j, (cifra, col, r1, r2, ex) in enumerate(randuri):
        y = y0 + j * h
        dreptunghi(d, (160, y + 20), (3348, y + h - 20), col, None, 8, 40)
        if len(cifra) == 1:
            text(d, (380, y + h / 2), cifra, 190, col, bold=True)
        else:
            text(d, (380, y + h / 2 - 50), "par", 80, col, bold=True)
            text(d, (380, y + h / 2 + 50), "sau 5", 80, col, bold=True)
        text(d, (640, y + h / 2 - 60), r1, 66, MOV, bold=True, ancora="lm")
        text(d, (640, y + h / 2 + 60), r2, 52 if len(r2) > 40 else 60, GRI, ancora="lm")
        text(d, (3290, y + h / 2), ex, 60, col, bold=True, ancora="rm")
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 5. fișa de calcul

def fisa_de_calcul(tip1):
    img, d = pagina(A4_PORT)
    if tip1:
        text(d, (1240, 170), "Fracția ajutătoare · numitorul se termină în 9", 70, MOV, bold=True)
        text(d, (1240, 280), "Restul trece în fața cifrei scrise: rest 3, cifra 1, împart mai departe 31.", 44, GRI)
        capete, lat_col = ["împart", "dă", "restul"], [300, 250, 250]
        porn = "Pornesc cu: ______"
    else:
        text(d, (1240, 170), "Fracția ajutătoare · numitorul se termină în 1", 70, MOV, bold=True)
        text(d, (1240, 280), "Restul trece în fața perechii până la 9: rest 1, cifra 4, perechea 5, împart 15.", 44, GRI)
        capete, lat_col = ["împart", "dă", "rest", "pereche"], [260, 200, 200, 280]
        porn = "Pornesc cu (sus − 1): ____"
    text(d, (160, 400), "Numele: ______________________", 56, MOV, ancora="lm")
    lat_tab = sum(lat_col)
    xs = (170, 1290)
    rand_h, nr = 92, 6
    for t in range(6):
        x0 = xs[t % 2]
        y0 = 540 + (t // 2) * 960
        text(d, (x0, y0), "Fracția: ______   Împart la: ___", 40, MOV, ancora="lm")
        text(d, (x0, y0 + 70), porn + "   Estimez: ______", 40, MOV, ancora="lm")
        yt = y0 + 130
        dreptunghi(d, (x0, yt), (x0 + lat_tab, yt + rand_h * (nr + 1)), MOV, None, 4, 16)
        linie(d, (x0, yt + rand_h), (x0 + lat_tab, yt + rand_h), MOV, 4)
        xx = x0
        for i, (c, w) in enumerate(zip(capete, lat_col)):
            text(d, (xx + w / 2, yt + rand_h / 2), c, 40, MOV, bold=True)
            xx += w
            if i < len(capete) - 1:
                linie(d, (xx, yt), (xx, yt + rand_h * (nr + 1)), GRI, 3)
        for r in range(2, nr + 1):
            linie(d, (x0, yt + r * rand_h), (x0 + lat_tab, yt + r * rand_h), GRI_DESCHIS, 3)
        text(d, (x0, yt + rand_h * (nr + 1) + 70), "Răspuns: 0, ___ ___ ___ ___ ___ ___", 42, MOV, bold=True, ancora="lm")
    subsol(d, 2480, 3508)
    return img


# ---------------------------------------------------------------- 6. porțile

def poarta(titlu, sub, exemplu, col):
    img, d = pagina(A4_LAT)
    dreptunghi(d, (120, 120), (3388, 2360), col, None, 24, 80)
    text(d, (1754, 900), titlu, 260, col, bold=True)
    text(d, (1754, 1300), sub, 110, MOV, bold=True)
    text(d, (1754, 1560), exemplu, 80, GRI)
    text(d, (1754, 2250), "Vama numitorilor", 50, GRI)
    return img


# ---------------------------------------------------------------- 7. cartonașele

def cartonase_fractii(fractii):
    img, d = pagina(A4_PORT)
    lat, inalt, marg, spatiu = 530, 610, 120, 40
    for i, (k, dd) in enumerate(fractii):
        x = marg + (i % 4) * (lat + spatiu)
        y = 180 + (i // 4) * (inalt + spatiu)
        dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
        fractie(d, x + lat / 2, y + inalt / 2, str(k), str(dd), 170, MOV, 14)
        text(d, (x + 50, y + 60), f"{k}/{dd}", 40, GRI, ancora="lm")
    text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
    return img


if __name__ == "__main__":
    n = "4.04 - "
    salveaza([cum_citesti()], IESIRE / (n + "1 Cum citesti fractia ajutatoare"))
    salveaza([pas_cu_pas(7, 39, 6, "7/39 pas cu pas", "Numitorul se termină în 9: împart la 4. Pornesc cu 7.",
                         ["Verific cu estimarea: 7/40 = 0,175, iar 7/39 e puțin mai mare.", "0,1794... se potrivește. A treia cifră e 9, nu 5."])],
             IESIRE / (n + "2 Pas cu pas, 7 supra 39"))
    salveaza([pas_cu_pas(1, 21, 6, "1/21 pas cu pas", "Numitorul se termină în 1: împart la 2. Pornesc cu 1 − 1 = 0.",
                         ["Verific cu estimarea: 1/20 = 0,05, iar 1/21 e puțin mai mic.", "0,0476... se potrivește. 09 înseamnă 9: restul 0 nu schimbă nimic."])],
             IESIRE / (n + "3 Pas cu pas, 1 supra 21"))
    salveaza([in_ce_se_termina()], IESIRE / (n + "4 In ce se termina numitorul"))
    salveaza([fisa_de_calcul(True), fisa_de_calcul(False)], IESIRE / (n + "5 Fisa de calcul"))
    salveaza([poarta("Se termină în 9", "Adaug 1 și împart", "7/39: împart la 4", MOV),
              poarta("Se termină în 1", "Tai 1-ul și împart", "1/21: împart la 2", VERDE),
              poarta("Înmulțesc întâi", "Se termină în 3 sau în 7", "1/13 = 3/39: împart la 4", TURCOAZ),
              poarta("Nu trece", "Numitor par sau terminat în 5", "7/12   3/40", ROZ)],
             IESIRE / (n + "6 Portile pentru jocul Vama numitorilor"), png=False)
    salveaza([cartonase_fractii(CARTONASE)], IESIRE / (n + "7 Cartonase pentru jocul Vama numitorilor"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
