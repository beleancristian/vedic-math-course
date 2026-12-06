"""Unelte comune pentru materialele de printat din ghidurile de predare (A4, 300 dpi).

Se desenează la dublă rezoluție și se micșorează la final, ca liniile și cercurile să iasă netede.
Ieșire: PNG (pentru ecranul mare) și PDF (pentru print), în folderul `Materiale/` al ghidului.
"""
import io
import math
import pathlib

import fitz
from PIL import Image, ImageDraw, ImageFont

S = 2  # desenăm la dublu, micșorăm la final
A4_LAT = (3508 * S, 2480 * S)   # culcat
A4_PORT = (2480 * S, 3508 * S)  # în picioare

MOV = "#292B6E"
ROZ = "#E40055"
PORTOCALIU = "#F39200"
TURCOAZ = "#0096A8"
VERDE = "#3AAA35"
GRI = "#9A9CB8"
GRI_DESCHIS = "#E6E7F0"
ALB = "#FFFFFF"

# Manrope, fontul SmartyKids (licență OFL, în `fonturi/`, ca să meargă pe orice calculator prin Drive).
FONT = pathlib.Path(__file__).resolve().parent / "fonturi" / "Manrope-VariableFont_wght.ttf"
_CACHE = {}


def font(px, bold=False):
    cheie = (int(px * S), bold)
    if cheie not in _CACHE:
        f = ImageFont.truetype(str(FONT), cheie[0])
        f.set_variation_by_name("Bold" if bold else "Medium")
        _CACHE[cheie] = f
    return _CACHE[cheie]


def pagina(format_=A4_LAT):
    img = Image.new("RGB", format_, ALB)
    return img, ImageDraw.Draw(img)


def text(d, xy, t, px, culoare=MOV, bold=False, ancora="mm"):
    d.text((xy[0] * S, xy[1] * S), t, font=font(px, bold), fill=culoare, anchor=ancora)


def cerc(d, c, r, contur=MOV, umplere=None, grosime=6):
    x, y = c
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], outline=contur, fill=umplere, width=int(grosime * S))


def linie(d, a, b, culoare=MOV, grosime=8):
    d.line([(a[0] * S, a[1] * S), (b[0] * S, b[1] * S)], fill=culoare, width=int(grosime * S))


def dreptunghi(d, a, b, contur=MOV, umplere=None, grosime=6, raza=30):
    d.rounded_rectangle([a[0] * S, a[1] * S, b[0] * S, b[1] * S], radius=int(raza * S), outline=contur, fill=umplere, width=int(grosime * S))


def punct_pe_cerc(c, r, k, n=10):
    """Poziția lui k pe un cerc cu n puncte: n sus, apoi 1, 2, ... în sensul acelor de ceasornic."""
    unghi = math.radians(-90 + 360 * (k % n) / n)
    return (c[0] + r * math.cos(unghi), c[1] + r * math.sin(unghi))


def subsol(d, lat, inalt, t="SmartyKids Târgu Mureș · matematică vedică"):
    text(d, (lat / 2, inalt - 70), t, 34, GRI)


def salveaza(pagini, cale_fara_extensie, png=True):
    """pagini: listă de imagini la dublă rezoluție. Scrie PDF (toate paginile) și PNG (prima pagină)."""
    cale = pathlib.Path(cale_fara_extensie)
    cale.parent.mkdir(parents=True, exist_ok=True)
    mici = [p.resize((p.width // S, p.height // S), Image.LANCZOS) for p in pagini]
    doc = fitz.open()
    for m in mici:
        buf = io.BytesIO()
        m.save(buf, format="PNG")
        lat, inalt = m.width * 72 / 300, m.height * 72 / 300  # puncte PDF, A4 la 300 dpi
        doc.new_page(width=lat, height=inalt).insert_image(fitz.Rect(0, 0, lat, inalt), stream=buf.getvalue())
    doc.save(cale.parent / (cale.name + ".pdf"), deflate=True)
    if png:
        mici[0].save(cale.parent / (cale.name + ".png"), dpi=(300, 300))
    return cale


def bila(d, x, y, activa):
    w, h = 115, 48
    pts = [(x - w, y), (x - 50, y - h), (x + 50, y - h), (x + w, y), (x + 50, y + h), (x - 50, y + h)]
    d.polygon([(a * S, b * S) for a, b in pts], fill=MOV if activa else GRI_DESCHIS, outline=MOV if activa else GRI, width=4 * S)


def abac(d, x0, y0, cifre, eticheta, goala=None, nume_tije=None):
    """Un abac (soroban) cu câte tije are `cifre`, de la stânga la dreapta.

    cifre: de exemplu (3, 7) pentru 37. Bilele puse (apropiate de grindă) sunt mov, cele libere gri.
    goala: indicele tijei încadrate cu roz (de exemplu tija care s-a golit).
    nume_tije: etichetele de sub tije; implicit, de la dreapta: unități, zeci, sute, mii.
    """
    n = len(cifre)
    implicit = ["unități", "zeci", "sute", "mii", "zeci de mii"]
    nume_tije = nume_tije or [implicit[n - 1 - i] for i in range(n)]
    lat, inalt, grinda = 120 + 320 * n, 1200, 330
    dreptunghi(d, (x0, y0), (x0 + lat, y0 + inalt), MOV, None, 14, 20)
    linie(d, (x0, y0 + grinda), (x0 + lat, y0 + grinda), MOV, 14)
    for i, (cifra, nume) in enumerate(zip(cifre, nume_tije)):
        x = x0 + 220 + i * 320
        if goala == i:
            dreptunghi(d, (x - 150, y0 + 20), (x + 150, y0 + inalt - 20), ROZ, None, 10, 30)
        linie(d, (x, y0 + 10), (x, y0 + inalt - 10), GRI, 6)
        sus = cifra >= 5
        bila(d, x, y0 + (grinda - 58 if sus else 70), sus)
        jos = cifra % 5
        for j in range(4):
            if j < jos:
                y = y0 + grinda + 60 + j * 100
            else:
                y = y0 + inalt - 60 - (3 - j) * 100
            bila(d, x, y, j < jos)
        text(d, (x, y0 + inalt + 70), nume, 52, GRI)
    text(d, (x0 + lat / 2, y0 + inalt + 210), eticheta, 130, MOV, bold=True)


def cartonase(numere, px, col):
    pagini = []
    lat, inalt, marg, spatiu = 530, 610, 120, 40
    for start in range(0, len(numere), 20):
        img, d = pagina(A4_PORT)
        for i, n in enumerate(numere[start:start + 20]):
            x = marg + (i % 4) * (lat + spatiu)
            y = 180 + (i // 4) * (inalt + spatiu)
            dreptunghi(d, (x, y), (x + lat, y + inalt), GRI, None, 4, 36)
            text(d, (x + lat / 2, y + inalt / 2 - 20), str(n), px, col, bold=True)
            # linia de sub număr arată unde e josul: 6 și 9, 18 și 81 nu se mai încurcă
            linie(d, (x + lat * 0.3, y + inalt / 2 + px * 0.42), (x + lat * 0.7, y + inalt / 2 + px * 0.42), col, 14)
            text(d, (x + 50, y + 60), str(n), 40, GRI, ancora="lm")
        text(d, (1240, 3440), "Se decupează pe liniile gri.", 40, GRI)
        pagini.append(img)
    return pagini
