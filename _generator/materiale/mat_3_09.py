"""Materialele de printat pentru ghidul 3.09 - Numărul-cheie (divizibilitatea prin osculație).

Rulare, din `_generator/`: ``python -X utf8 materiale/mat_3_09.py``.
Scrie în `Ghiduri de predare/Treapta 3/3.09 - Numarul-cheie/Materiale/`.
"""
import pathlib
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from desen import (A4_LAT, A4_PORT, ALB, GRI, GRI_DESCHIS, MOV, PORTOCALIU, ROZ, S, TURCOAZ, VERDE,
                   abac, dreptunghi, font, linie, pagina, salveaza, subsol, text)

RADACINA = pathlib.Path(__file__).resolve().parents[2]
IESIRE = (RADACINA / "Ghiduri de predare" / "Treapta 3"
          / "3.09 - Numarul-cheie" / "Materiale")

# Cheile: împărțitorul, numărul terminat în 9 din tabla lui, cheia.
CHEI = [(19, 19, 2), (29, 29, 3), (39, 39, 4), (49, 49, 5), (7, 49, 5), (13, 39, 4), (23, 69, 7)]

# Cartonașele jocului „Paznicul porții”: câte 12 pe poartă (4 copii × 3), jumătate „da”, jumătate „nu”.
PORTI = {
    19: [722, 541, 2451, 2322, 779, 1193, 988, 1477, 2698, 1314, 1653, 725],
    29: [1363, 379, 2813, 1684, 841, 2569, 1769, 2178, 638, 2104, 1914, 374],
    7: [679, 418, 854, 201, 224, 335, 161, 356, 497, 793, 315, 927],
}


def cheia(d):
    for imp, _, k in CHEI:
        if imp == d:
            return k
    raise KeyError(d)


def lant(n, k):
    """Lanțul: tai ultima cifră, o înmulțesc cu cheia, o adun la ce a rămas; mă opresc la două cifre."""
    r = [n]
    while n >= 100:
        n = n // 10 + (n % 10) * k
        r.append(n)
    return r


def lat_text(t, px, bold=True):
    return font(px, bold).getlength(t) / S


def sageata(d, a, b, col, gros=14, varf=50):
    linie(d, a, (b[0] - varf, b[1]), col, gros)
    d.polygon([((b[0] - varf) * S, (b[1] - varf * 0.7) * S), (b[0] * S, b[1] * S),
               ((b[0] - varf) * S, (b[1] + varf * 0.7) * S)], fill=col)


# ---------------------------------------------------------------- 1. lanțul lui 2774

def lantul_lui_2774():
    img, d = pagina(A4_LAT)
    text(d, (1754, 170), "Se împarte 2774 exact la 19?", 120, MOV, bold=True)
    text(d, (1754, 310), "Numărul-cheie al lui 19 e 2, pentru că 19 + 1 = 20.", 66, ROZ, bold=True)

    def rand(y, rest, taiat, inmultire, adunare):
        px = 150
        x = 260
        text(d, (x, y), rest, px, MOV, bold=True, ancora="lm")
        x2 = x + lat_text(rest, px) + 10
        text(d, (x2, y), taiat, px, ROZ, bold=True, ancora="lm")
        w = lat_text(taiat, px)
        linie(d, (x2 - 15, y + 55), (x2 + w + 15, y - 55), ROZ, 14)
        text(d, (x2 + w / 2, y + 125), "tai", 50, ROZ, bold=True)
        sageata(d, (1060, y), (1250, y), GRI)
        text(d, (1330, y), inmultire, 96, ROZ, bold=True, ancora="lm")
        sageata(d, (2130, y), (2320, y), GRI)
        text(d, (2400, y), adunare, 96, MOV, bold=True, ancora="lm")

    text(d, (560, 470), "tai ultima cifră", 54, GRI)
    text(d, (1690, 470), "o înmulțesc cu cheia", 54, GRI)
    text(d, (2800, 470), "o adun la ce a rămas", 54, GRI)
    rand(680, "277", "4", "4 × 2 = 8", "277 + 8 = 285")
    rand(1030, "28", "5", "5 × 2 = 10", "28 + 10 = 38")

    dreptunghi(d, (260, 1330), (3248, 1780), TURCOAZ, None, 10, 40)
    text(d, (1754, 1430), "Am ajuns la două cifre: mă uit în tabla lui 19.", 70, TURCOAZ, bold=True)
    tabla = [19, 38, 57, 76, 95]
    x = 1754 - (len(tabla) - 1) * 300 / 2
    for m in tabla:
        if m == 38:
            dreptunghi(d, (x - 130, 1540), (x + 130, 1720), ROZ, None, 10, 30)
        text(d, (x, 1630), str(m), 110, ROZ if m == 38 else MOV, bold=True)
        x += 300

    text(d, (1754, 1960), "Pe caiet:   2774  →  285  →  38.   Da!", 104, MOV, bold=True)
    text(d, (1754, 2150), "38 e în tabla lui 19, deci 2774 se împarte exact la 19.", 62, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 2. cheile și tablele

def cheile_si_tablele():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Cheile și tablele", 120, MOV, bold=True)
    text(d, (1754, 290), "Cauți în tablă un număr terminat în 9, adaugi 1 și numeri zecile: acolo e cheia.", 58, GRI)
    col = [150, 480, 1320, 1620, 3358]
    capete = ["împart la", "de unde vine cheia", "cheia", "tabla până la 100"]
    y0, h_cap, h = 370, 120, 228
    y_jos = y0 + h_cap + h * len(CHEI)
    dreptunghi(d, (col[0], y0), (col[-1], y_jos), MOV, None, 6, 24)
    linie(d, (col[0], y0 + h_cap), (col[-1], y0 + h_cap), MOV, 6)
    for xc in col[1:-1]:
        linie(d, (xc, y0), (xc, y_jos), GRI, 4)
    for i, c in enumerate(capete):
        text(d, ((col[i] + col[i + 1]) / 2, y0 + h_cap / 2), c, 50, MOV, bold=True)
    for j, (imp, noua, k) in enumerate(CHEI):
        y = y0 + h_cap + j * h
        ym = y + h / 2
        if j:
            linie(d, (col[0], y), (col[-1], y), GRI, 3)
        text(d, ((col[0] + col[1]) / 2, ym), str(imp), 110, MOV, bold=True)
        if imp == noua:
            de_unde = f"{noua} + 1 = {noua + 1}"
            text(d, ((col[1] + col[2]) / 2, ym), de_unde, 70, MOV)
        else:
            text(d, ((col[1] + col[2]) / 2, ym - 42), f"{imp} × {noua // imp} = {noua}", 60, MOV)
            text(d, ((col[1] + col[2]) / 2, ym + 42), f"{noua} + 1 = {noua + 1}", 60, MOV)
        text(d, ((col[2] + col[3]) / 2, ym), str(k), 130, ROZ, bold=True)
        multipli = [imp * i for i in range(1, 100 // imp + 1)]
        if len(multipli) > 7:
            linii = [multipli[:7], multipli[7:]]
        else:
            linii = [multipli]
        for li, grup in enumerate(linii):
            yy = ym if len(linii) == 1 else ym + (li - 0.5) * 88
            t = "   ".join(str(m) for m in grup)
            text(d, (col[3] + 70, yy), t, 70 if len(linii) == 1 else 62, TURCOAZ, bold=True, ancora="lm")
    text(d, (1754, y_jos + 100), "La 7 cheia e 5, nu 7: vine din 49 + 1 = 50.", 64, ROZ, bold=True)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 3. lanțul pe abac (propunerea noastră)

def abac_mic(cifre, eticheta, scos, goala=None, scara=0.6):
    """Un abac desenat pe o foaie separată și micșorat; tijele din `scos` (de la dreapta) se albesc."""
    n = len(cifre)
    lat, inalt = 120 + 320 * n, 1200 + 330
    sub = Image.new("RGB", ((lat + 40) * S, (inalt + 40) * S), ALB)
    ds = ImageDraw.Draw(sub)
    abac(ds, 20, 20, cifre, eticheta, goala=goala)
    if scos:
        voal = Image.new("RGB", sub.size, ALB)
        masca = Image.new("L", sub.size, 0)
        dm = ImageDraw.Draw(masca)
        for i in range(n - scos, n):
            x = 20 + 220 + i * 320
            # albim doar interiorul, fără cadru și fără grindă
            dm.rectangle([(x - 160) * S, 38 * S, (x + 160) * S, (20 + 330 - 10) * S], fill=170)
            dm.rectangle([(x - 160) * S, (20 + 330 + 10) * S, (x + 160) * S, (20 + 1200 - 18) * S], fill=170)
        sub = Image.composite(voal, sub, masca)
    w, h = int(sub.width * scara), int(sub.height * scara)
    return sub.resize((w, h), Image.LANCZOS)


def lantul_pe_abac():
    img, d = pagina(A4_LAT)
    text(d, (1754, 160), "Lanțul pe abac: 2774 la 19", 120, MOV, bold=True)
    text(d, (1754, 290), "Ștergi cifra din dreapta și aduni de două ori cât ea pe tija din stânga ei.", 60, GRI)
    stari = [((2, 7, 7, 4), "2774", 0, None), ((2, 8, 5, 0), "2850", 1, 2), ((3, 8, 0, 0), "3800", 2, 0)]
    xs = [120, 1300, 2480]
    for x, (cifre, et, scos, goala) in zip(xs, stari):
        mic = abac_mic(cifre, et, scos, goala)
        img.paste(mic, (x * S, 400 * S))
    lat_mic = int((1400 + 40) * 0.6)
    for i in range(2):
        a = xs[i] + lat_mic - 20
        b = xs[i + 1] + 30
        sageata(d, (a, 780), (b, 780), ROZ, 12, 40)
    randuri = [
        (xs[0], ["Pornești de la 2774."]),
        (xs[1], ["Ștergi 4.", "Aduni 8 pe tija zecilor.", "Citești 285."]),
        (xs[2], ["Ștergi 5.", "Aduni 10 de la tija sutelor.", "Citești 38: e în tabla lui 19."]),
    ]
    for x, linii in randuri:
        y = 1420
        for i, t in enumerate(linii):
            ultim = i == len(linii) - 1 and len(linii) > 1
            text(d, (x + lat_mic / 2, y), t, 58, ROZ if ultim else MOV, bold=ultim)
            y += 95
    text(d, (1754, 1880), "Tijele albite nu se mai citesc: zerourile de la coadă nu contează.", 64, MOV, bold=True)
    text(d, (1754, 2010), "Cadrul roz arată tija care s-a schimbat.", 56, GRI)
    subsol(d, 3508, 2480)
    return img


# ---------------------------------------------------------------- 4. cartonașele jocului

def cartonase_porti():
    """Cartonașe cu poarta scrisă în colț (nu doar culoarea), 20 pe pagină, plus 4 goale."""
    toate = [(p, n) for p in (19, 29, 7) for n in PORTI[p]] + [(None, None)] * 4
    culori = {19: MOV, 29: ROZ, 7: TURCOAZ, None: GRI}
    pagini = []
    lat, inalt, marg, spatiu = 530, 610, 120, 40
    for start in range(0, len(toate), 20):
        img, d = pagina(A4_PORT)
        for i, (p, n) in enumerate(toate[start:start + 20]):
            x = marg + (i % 4) * (lat + spatiu)
            y = 180 + (i // 4) * (inalt + spatiu)
            col = culori[p]
            dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
            if p is None:
                text(d, (x + lat / 2, y + 90), "poarta ___", 44, GRI, bold=True)
                linie(d, (x + 70, y + inalt / 2 + 60), (x + lat - 70, y + inalt / 2 + 60), GRI, 6)
                text(d, (x + lat / 2, y + inalt - 80), "scrie tu un număr", 38, GRI)
                continue
            text(d, (x + lat / 2, y + 90), f"poarta lui {p}", 44, col, bold=True)
            px = 190 if n < 1000 else 145
            text(d, (x + lat / 2, y + inalt / 2 + 20), str(n), px, col, bold=True)
            # linia de sub număr arată unde e josul
            linie(d, (x + lat * 0.22, y + inalt / 2 + 20 + px * 0.45), (x + lat * 0.78, y + inalt / 2 + 20 + px * 0.45), col, 12)
            text(d, (x + lat / 2, y + inalt - 70), f"cheia {cheia(p)}", 40, GRI)
        text(d, (1240, 3440), "Se decupează pe liniile gri. Poarta e scrisă pe fiecare cartonaș.", 40, GRI)
        pagini.append(img)
    return pagini


if __name__ == "__main__":
    for imp, noua, k in CHEI:
        assert noua % imp == 0 and noua % 10 == 9 and (noua + 1) // 10 == k and (10 * k - 1) % imp == 0
    for p, numere in PORTI.items():
        da = [n for n in numere if n % p == 0]
        assert len(numere) == 12 and len(da) == 6 and all(n % 10 for n in numere), p
        for n in numere:
            l = lant(n, cheia(p))
            assert (l[-1] % p == 0) == (n % p == 0)
            print(f"poarta {p}: {n}: {' → '.join(map(str, l))}  {'da' if n % p == 0 else 'nu'}"
                  + (f" ({p} × {n // p})" if n % p == 0 else f" (rest {n % p})"))
    assert lant(2774, 2) == [2774, 285, 38] and 2774 == 19 * 146
    n = "3.09 - "
    salveaza([lantul_lui_2774()], IESIRE / (n + "1 Lantul lui 2774"))
    salveaza([cheile_si_tablele()], IESIRE / (n + "2 Cheile si tablele"))
    salveaza([lantul_pe_abac()], IESIRE / (n + "3 Lantul pe abac"))
    salveaza(cartonase_porti(), IESIRE / (n + "4 Cartonase pentru jocul Paznicul portii"), png=False)
    for f in sorted(IESIRE.iterdir()):
        print(f.name, f.stat().st_size // 1024, "KB")
