"""Materialele de printat pentru ghidul 2.10 - Fâșia care alunecă (vertical și încrucișat, 3 × 2 și 3 × 3).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_2_10.py``.
Scrie în `Ghiduri de predare/Treapta 2/2.10 - Fasia care aluneca/Materiale/`.

Fâșia de decupat (materialul 4) are căsuțele exact cât cele de pe fișa copilului (materialul 3),
ca să alunece sub cifrele tipărite. Dacă schimbi CASUTA sau PAS, se schimbă pe amândouă.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   cartonase, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 2"
          / "2.10 - Fasia care aluneca" / "Materiale")

# Mărimea căsuțelor pe fișă și pe fâșie (pixeli la 300 dpi): 150 px = 1,27 cm, pasul 170 px = 1,44 cm.
CASUTA, PAS = 150, 170
MARGINE_FASIE, CODITA = 16, 260


def text_incape(d, xy, t, px, lat_max, culoare=MOV, bold=False, ancora="mm"):
    """Scrie textul, micșorat cât trebuie ca să nu treacă de lat_max."""
    while px > 20 and font(px, bold).getlength(t) / S > lat_max:
        px -= 2
    text(d, xy, t, px, culoare, bold, ancora)


def sageata(d, a, b, culoare, grosime=14, varf=50):
    """Săgeată orizontală de la a la b (b la dreapta lui a)."""
    linie(d, a, (b[0] - varf, b[1]), culoare, grosime)
    d.polygon([((b[0] - varf) * S, (b[1] - varf * 0.7) * S), (b[0] * S, b[1] * S),
               ((b[0] - varf) * S, (b[1] + varf * 0.7) * S)], fill=culoare)


def casute(d, x0, y0, cifre, lat, inalt, pas, px, culori, contur=MOV, grosime=6):
    """Cifre în căsuțe, una lângă alta. culori: culoarea fiecărei cifre (sau None pentru căsuță goală)."""
    for i, c in enumerate(cifre):
        x = x0 + i * pas
        dreptunghi(d, (x, y0), (x + lat, y0 + inalt), contur, ALB, grosime, 18)
        if c:
            text(d, (x + lat / 2, y0 + inalt / 2), c, px, culori[i], bold=True)


def fasie(d, x0, y0, cifre, lat=CASUTA, inalt=CASUTA, pas=PAS, marg=MARGINE_FASIE, codita=CODITA,
          px=100, culori=None, contur=GRI, umplere=ALB, grosime=5, contur_casute=MOV):
    """Fâșia de hârtie: două căsuțe și o codiță cu săgeată, de care o ții când o muți la dreapta.

    (x0, y0) e colțul stâng de sus al primei căsuțe, ca fâșia să se alinieze cu cifrele de deasupra.
    """
    culori = culori or [MOV, MOV]
    x_capat = x0 + pas + lat + marg + codita
    dreptunghi(d, (x0 - marg, y0 - marg), (x_capat, y0 + inalt + marg), contur, umplere, grosime, 14)
    casute(d, x0, y0, cifre, lat, inalt, pas, px, culori, contur_casute, 5)
    # săgeata de pe codiță: fâșia alunecă spre dreapta
    xa = x0 + pas + lat + marg + codita * 0.15
    xb = x0 + pas + lat + marg + codita * 0.85
    sageata(d, (xa, y0 + inalt / 2), (xb, y0 + inalt / 2), contur, max(6, inalt * 0.07), inalt * 0.28)


# ---------------------------------------------------------------- 1. Fâșia pe pași, 123 × 12

PASI_32 = [
    ("1. Vertical în stânga", ROZ, 0, [(0, 0)], ["1 × 1 = 1"], "1"),
    ("2. În cruce", PORTOCALIU, 0, [(0, 1), (1, 0)], ["1 × 2 + 2 × 1 = 4", "1 × 10 + 4 = 14"], "14"),
    ("3. Mut fâșia, în cruce", PORTOCALIU, 1, [(1, 1), (2, 0)], ["2 × 2 + 3 × 1 = 7", "14 × 10 + 7 = 147"], "147"),
    ("4. Vertical în dreapta", TURCOAZ, 1, [(2, 1)], ["3 × 2 = 6", "147 × 10 + 6 = 1476"], "1476"),
]


def fasia_pe_pasi():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Fâșia care alunecă: 123 × 12", 116, MOV, bold=True)
    text(d, (1754, 290), "12 stă pe o fâșie de hârtie și alunecă pe sub 123", 62, GRI)
    lat_panou, spatiu, x_start = 800, 42, 90
    lat, inalt, pas, px = 170, 180, 190, 120
    for k, (titlu, col, poz, perechi, calcule, minte) in enumerate(PASI_32):
        x_st = x_start + k * (lat_panou + spatiu)
        cx = x_st + lat_panou / 2
        dreptunghi(d, (x_st, 420), (x_st + lat_panou, 1930), col, None, 8, 40)
        text_incape(d, (cx, 510), titlu, 62, lat_panou - 60, col, bold=True)
        x0 = cx - (2 * pas + lat) / 2
        y_sus, y_fasie = 620, 1010
        folosite_sus = {i for i, _ in perechi}
        folosite_jos = {j for _, j in perechi}
        casute(d, x0, y_sus, "123", lat, inalt, pas, px,
               [col if i in folosite_sus else GRI for i in range(3)])
        fasie(d, x0 + poz * pas, y_fasie, "12", lat, inalt, pas, 18, 80, px,
              [col if j in folosite_jos else GRI for j in range(2)], GRI, GRI_DESCHIS, 6)
        for i, j in perechi:
            xa = x0 + i * pas + lat / 2
            xb = x0 + (poz + j) * pas + lat / 2
            if i != j + poz:  # în cruce: liniile pleacă de lângă cifre, ca să nu le acopere
                a = (xa + (45 if xb > xa else -45), y_sus + inalt + 12)
                b = (xb + (-45 if xb > xa else 45), y_fasie - 30)
            else:
                a, b = (xa, y_sus + inalt + 12), (xb, y_fasie - 30)
            linie(d, a, b, col, 16)
        if k == 2:
            text(d, (cx, 1290), "fâșia a alunecat o cifră", 46, GRI)
        y = 1420
        for t in calcule:
            text_incape(d, (cx, y), t, 64, lat_panou - 70, MOV, bold=True)
            y += 100
        text(d, (cx, 1680), "în minte:", 52, GRI)
        text(d, (cx, 1820), minte, 130, col, bold=True)
    for k in range(3):
        x = x_start + (k + 1) * (lat_panou + spatiu) - spatiu / 2
        sageata(d, (x - 90, 1820), (x + 90, 1820), MOV, 12, 40)
    text(d, (1754, 2090), "123 × 12 = 1476", 110, MOV, bold=True)
    text(d, (1754, 2230), "Vertical la început, în cruce în fiecare loc al fâșiei, vertical la sfârșit.", 58, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 2. Cinci pași, 234 × 321

PASI_33 = [
    ("1. Vertical", "în stânga · 1 produs", ROZ, [(0, 0)], ["2 × 3 = 6"], "6"),
    ("2. În cruce", "în stânga · 2 produse", PORTOCALIU, [(0, 1), (1, 0)],
     ["2 × 2 + 3 × 3 = 13", "6 × 10 + 13 = 73"], "73"),
    ("3. Crucea mare", "3 produse", VERDE, [(0, 2), (2, 0), (1, 1)],
     ["2 × 1 + 4 × 3 + 3 × 2", "2 + 12 + 6 = 20", "73 × 10 + 20 = 750"], "750"),
    ("4. În cruce", "în dreapta · 2 produse", PORTOCALIU, [(1, 2), (2, 1)],
     ["3 × 1 + 4 × 2 = 11", "750 × 10 + 11 = 7511"], "7511"),
    ("5. Vertical", "în dreapta · 1 produs", TURCOAZ, [(2, 2)], ["4 × 1 = 4", "7511 × 10 + 4 = 75114"], "75114"),
]


def cinci_pasi():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Trei cifre ori trei cifre: 234 × 321", 112, MOV, bold=True)
    text(d, (1754, 290), "Cinci pași, cu 1, 2, 3, 2 și 1 produse. Tot ce am, ori 10, plus bucata nouă.", 60, GRI)
    lat_panou, spatiu, x_start = 650, 22, 76
    pas, px, dy = 170, 140, 330
    for k, (titlu, sub, col, perechi, calcule, minte) in enumerate(PASI_33):
        x_st = x_start + k * (lat_panou + spatiu)
        cx = x_st + lat_panou / 2
        dreptunghi(d, (x_st, 420), (x_st + lat_panou, 1930), col, None, 8, 40)
        text_incape(d, (cx, 505), titlu, 64, lat_panou - 50, col, bold=True)
        text_incape(d, (cx, 585), sub, 42, lat_panou - 50, GRI)
        xs = [cx - pas, cx, cx + pas]
        y_sus = 760
        sus = {i for i, _ in perechi}
        jos = {j for _, j in perechi}
        for i in range(3):
            text(d, (xs[i], y_sus), "234"[i], px, col if i in sus else GRI, bold=True)
            text(d, (xs[i], y_sus + dy), "321"[i], px, col if i in jos else GRI, bold=True)
        for i, j in perechi:
            if i == j:
                a, b = (xs[i], y_sus + 95), (xs[j], y_sus + dy - 95)
            else:
                a = (xs[i] + (40 if j > i else -40), y_sus + 90)
                b = (xs[j] + (-40 if j > i else 40), y_sus + dy - 90)
            linie(d, a, b, col, 16)
        y = 1330 if len(calcule) == 3 else 1380
        for t in calcule:
            text_incape(d, (cx, y), t, 56, lat_panou - 50, MOV, bold=True)
            y += 88
        text(d, (cx, 1680), "în minte:", 50, GRI)
        text_incape(d, (cx, 1820), minte, 120, lat_panou - 60, col, bold=True)
    text(d, (1754, 2090), "234 × 321 = 75114", 110, MOV, bold=True)
    text(d, (1754, 2230), "O linie, o cruce, o cruce cu o linie prin mijloc, o cruce, o linie.", 58, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 3. Fișa copilului

FISA = [
    ("123 × 12", "123", ("1", "14", "147", "1476")),
    ("213 × 12", "213", None),
    ("132 × 21", "132", None),
    ("221 × 13", "221", None),
    ("142 × 23", "142", None),
    ("263 × 31", "263", None),
    ("24 × 356", "356", None),
]


def fisa_copilului():
    img, d = pagina(A4_PORT)
    text(d, (1240, 170), "Fâșia care alunecă", 100, MOV, bold=True)
    text(d, (130, 300), "Numele: ______________________", 56, MOV, ancora="lm")
    instructiuni = [
        "1. Scrie cu creionul numărul scurt pe fâșie.",
        "2. Pune fâșia sub primele cifre. După prima cruce, mut-o o cifră la dreapta.",
        "3. Scrie în căsuțe numărul din minte: ce am, ori 10, plus bucata nouă.",
    ]
    for r, t in enumerate(instructiuni):
        text_incape(d, (130, 400 + r * 72), t, 48, 2240, MOV, ancora="lm")
    etichete = ("stânga", "cruce", "cruce", "dreapta")
    x_nr, x_pasi, lat_pas, spatiu_pas = 500, 1330, 230, 40
    y0, pas_y = 660, 400
    for r, (eticheta, lung, model) in enumerate(FISA):
        y = y0 + r * pas_y
        gri = model is not None
        if r == 0:
            text(d, (130, y - 30), "Model:", 42, GRI, bold=True, ancora="lm")
        if r == 1:
            linie(d, (130, y - 26), (2350, y - 26), GRI_DESCHIS, 4)
        text_incape(d, (130, y + CASUTA / 2), eticheta, 64, 350, GRI if gri else MOV, bold=True, ancora="lm")
        casute(d, x_nr, y, lung, CASUTA, CASUTA, PAS, 100, [GRI if gri else MOV] * 3, GRI if gri else MOV, 5)
        if gri:  # la model, fâșia e desenată în primul loc
            fasie(d, x_nr, y + CASUTA + 14 + MARGINE_FASIE, "12", culori=[GRI, GRI], contur=GRI,
                  umplere=GRI_DESCHIS, contur_casute=GRI)
        for k, et in enumerate(etichete):
            x = x_pasi + k * (lat_pas + spatiu_pas)
            dreptunghi(d, (x, y), (x + lat_pas, y + CASUTA + 20), GRI if gri else MOV, None, 5, 22)
            text(d, (x + lat_pas / 2, y + CASUTA + 60), et, 38, GRI)
            if model:
                text_incape(d, (x + lat_pas / 2, y + (CASUTA + 20) / 2), model[k], 80, lat_pas - 24, GRI, bold=True)
            if k < 3:
                sageata(d, (x + lat_pas + 4, y + 85), (x + lat_pas + spatiu_pas - 4, y + 85), GRI, 5, 16)
    subsol(d, 2480, 3508)
    return img


# ---------------------------------------------------------------- 4. Fâșiile de decupat

def fasii_de_decupat():
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Fâșiile care alunecă", 100, MOV, bold=True)
    for r, t in enumerate([
        "Se decupează pe linia gri. Câte o fâșie de copil; restul sunt de rezervă.",
        "Copilul scrie cu creionul numărul scurt, o cifră în fiecare căsuță, și șterge la final.",
        "Căsuțele au mărimea celor de pe fișă, ca fâșia să stea exact sub cifre.",
    ]):
        text_incape(d, (1240, 330 + r * 70), t, 46, 2200, GRI)
    col_x = (450, 1450)
    for r in range(5):
        for c in range(2):
            x0 = col_x[c]
            y0 = 700 + r * 520
            fasie(d, x0, y0, "  ", contur=GRI, umplere=ALB, grosime=4)
    subsol(d, 2480, 3508)
    return img


# ---------------------------------------------------------------- 5. Cartonașe și fâșia mare, pentru joc

def fasia_mare():
    """Fâșia mare pentru jocul de la masă: pe ea se pun cele două cartonașe ale numărului scurt."""
    img, d = pagina(A4_PORT)
    text(d, (1240, 180), "Fâșia mare, pentru joc", 96, MOV, bold=True)
    text_incape(d, (1240, 320), "Pui pe căsuțe cartonașele numărului scurt și muți fâșia cu tot cu ele.", 48, 2200, GRI)
    text_incape(d, (1240, 390), "Căsuțele au mărimea cartonașelor cu cifre. A doua fâșie e de rezervă.", 48, 2200, GRI)
    lat, inalt, pas = 530, 610, 560
    for y0 in (620, 1820):
        fasie(d, 530, y0, "  ", lat, inalt, pas, 30, 330, 200, contur=GRI, umplere=ALB, grosime=6,
              contur_casute=GRI)
        for i, t in enumerate(("zeci", "unități")):
            text(d, (530 + i * pas + lat / 2, y0 + inalt / 2), t, 54, GRI, bold=True)
    subsol(d, 2480, 3508)
    return img


if __name__ == "__main__":
    n = "2.10 - "
    salveaza([fasia_pe_pasi()], IESIRE / (n + "1 Fasia care aluneca, 123 ori 12"))
    salveaza([cinci_pasi()], IESIRE / (n + "2 Cinci pasi, 234 ori 321"))
    salveaza([fisa_copilului()], IESIRE / (n + "3 Fisa copilului, fasia"))
    salveaza([fasii_de_decupat()], IESIRE / (n + "4 Fasiile de decupat"))
    cifre = [k for k in range(10) for _ in range(2)]
    salveaza(cartonase(cifre, 360, MOV) + [fasia_mare()], IESIRE / (n + "5 Cartonase cu cifre si fasia mare, pentru joc"))
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
