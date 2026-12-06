"""Face PDF-ul de citit al fiecărui ghid de predare, lângă fișierul .md.

Profesoarele citesc PDF-ul; .md-ul rămâne sursa (în el se scrie, în el pune generatorul exercițiile).
Markdownul ghidurilor e transformat aici în HTML (doar ce folosesc ghidurile: titluri, paragrafe,
liste, tabele, blocuri de calcul, imaginile ``![[x.png|480]]``), iar Chrome îl tipărește pe A4,
cu fontul Manrope și culorile SmartyKids.

Rulare, din acest folder:
    python -X utf8 ghid_pdf.py                # toate ghidurile
    python -X utf8 ghid_pdf.py "../Ghiduri de predare/.../Ghid 1.01 - ....md"
Se rulează din nou după orice schimbare într-un ghid.
"""
import html
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

AICI = pathlib.Path(__file__).resolve().parent
GHIDURI = AICI.parent / "Ghiduri de predare"
FONT = AICI / "materiale" / "fonturi" / "Manrope-VariableFont_wght.ttf"
CHROME = [
    pathlib.Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    pathlib.Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
]
IMAGINI_TEMP = None  # folderul temporar al ghidului la care se lucrează; îl setează fa_pdf
# Rândul de sub „Exercițiile” e o notă pentru cine scrie ghidul, nu pentru profesoară.
NOTA_GENERATOR = "_Răspunsurile sunt calculate automat, nu scrise de mână._"

CSS = """
@font-face { font-family: Manrope; src: url("__FONT__"); font-weight: 200 800; }
@page {
  size: A4; margin: 16mm 17mm 18mm;
  @bottom-left { content: "__SUBSOL__"; font: 500 8pt Manrope; color: #8a8a99; }
  @bottom-right { content: "pagina " counter(page) " din " counter(pages); font: 500 8pt Manrope; color: #8a8a99; }
}
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Manrope, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1f1f2b; margin: 0; }
.antet { border-bottom: 3px solid #E40055; padding-bottom: 8pt; margin-bottom: 12pt; }
.antet .eticheta { font-size: 8.5pt; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: #E40055; }
.antet h1 { font-size: 22pt; line-height: 1.15; font-weight: 800; color: #292B6E; margin: 4pt 0 0; }
.antet h1 .cod { color: #F39200; margin-right: 6pt; }
.intro { font-style: italic; color: #4a4a5a; }
h2 { font-size: 14.5pt; font-weight: 800; color: #292B6E; margin: 20pt 0 6pt; padding-bottom: 3pt;
     border-bottom: 1.5px solid #d9d9e6; break-after: avoid; }
h3 { font-size: 11.5pt; font-weight: 700; color: #0096A8; margin: 12pt 0 4pt; break-after: avoid; }
p { margin: 0 0 7pt; orphans: 3; widows: 3; }
strong { font-weight: 700; color: #16163d; }
em { font-style: italic; }
ul, ol { margin: 0 0 8pt; padding-left: 18pt; }
li { margin-bottom: 3pt; }
li > ul, li > ol { margin: 3pt 0 0; }
code { font-family: Consolas, monospace; font-size: 9.5pt; background: #f0f0f5; padding: 0 3pt; border-radius: 3pt; }
pre { font-family: Consolas, monospace; font-size: 10.5pt; line-height: 1.6; background: #f6f6fa;
      border-left: 3px solid #F39200; padding: 7pt 10pt; margin: 0 0 9pt; break-inside: avoid; white-space: pre; }
table { width: 100%; border-collapse: collapse; margin: 0 0 10pt; font-size: 9.8pt; }
th, td { border: 1px solid #d9d9e6; padding: 4pt 6pt; text-align: left; vertical-align: top; }
th { background: #292B6E; color: #fff; font-weight: 700; }
tr { break-inside: avoid; }
table.pescurt td:first-child { width: 28%; background: #f3f3f8; }
.exercitii ol { columns: 2; column-gap: 18pt; }
.exercitii ol li { break-inside: avoid; }
.exercitii h3 { color: #E40055; }
p.raspunsuri { background: #fff4e5; border-left: 3px solid #F39200; padding: 5pt 8pt; font-size: 9.8pt; break-inside: avoid; }
.bara { display: inline-block; line-height: 0.95; border-top: 1.3px solid currentColor; }
.exercitii ol { break-inside: avoid; }
figure { margin: 10pt 0; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; max-height: 118mm; border: 1px solid #e3e3ec; }
"""


BARA = re.compile(r"(\S)̄")


def bare(t):
    """Cifra cu bară (scrisă cu semnul combinat U+0304) iese strâmb în orice font; o desenăm ca linie deasupra."""
    return BARA.sub(lambda m: f'<span class="bara">{m.group(1)}</span>', t)


def inline(t):
    """Formatarea din interiorul unui rând: bold, italic, cod, linkuri Obsidian."""
    t = bare(html.escape(t, quote=False))
    t = re.sub(r"\\([|*_\[\]#`\\])", r"\1", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", t)
    t = re.sub(r"\[\[([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"(?<![\w])_(?!\s)(.+?)(?<!\s)_(?![\w])", r"<em>\1</em>", t)
    return t


def celule(linie):
    linie = linie.strip()
    if linie.startswith("|"):
        linie = linie[1:]
    if linie.endswith("|") and not linie.endswith("\\|"):
        linie = linie[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", linie)]


def tabel(randuri):
    cap = celule(randuri[0])
    corp = [celule(r) for r in randuri[2:]]
    clasa = ' class="pescurt"' if not any(cap) else ""
    out = [f"<table{clasa}>"]
    if any(cap):
        out.append("<tr>" + "".join(f"<th>{inline(c)}</th>" for c in cap) + "</tr>")
    for r in corp:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</table>")
    return "\n".join(out)


ELEMENT_LISTA = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")


def lista(randuri):
    """Liste cu un nivel de indentare (2 spații sau mai mult) și rânduri de continuare."""
    elemente = []  # (nivel, tip, text)
    for r in randuri:
        m = ELEMENT_LISTA.match(r)
        if m:
            nivel = 1 if len(m.group(1).replace("\t", "  ")) >= 2 else 0
            tip = "ul" if m.group(2) in "-*+" else "ol"
            elemente.append([nivel, tip, inline(m.group(3))])
        elif elemente:
            elemente[-1][2] += "<br>" + inline(r.strip())
    out, deschise = [], []
    for nivel, tip, text in elemente:
        while len(deschise) > nivel + 1:
            out.append(f"</li></{deschise.pop()}>")
        if len(deschise) == nivel + 1 and deschise[-1] != tip:
            out.append(f"</li></{deschise.pop()}>")
        if len(deschise) < nivel + 1:
            out.append(f"<{tip}>")
            deschise.append(tip)
        else:
            out.append("</li>")
        out.append(f"<li>{text}")
    while deschise:
        out.append(f"</li></{deschise.pop()}>")
    return "".join(out)


def imagine(nume, folder):
    cale = folder / "Materiale" / nume
    if not cale.exists():
        gasite = list(GHIDURI.rglob(nume))
        if not gasite:
            raise FileNotFoundError(f"imaginea {nume} nu există")
        cale = gasite[0]
    # Și imaginile de la căi lungi rămân goale în Chrome: le copiem lângă pagina HTML temporară.
    copie = IMAGINI_TEMP / f"imagine_{len(list(IMAGINI_TEMP.iterdir()))}.png"
    shutil.copyfile(cale, copie)
    return f'<figure><img src="{copie.as_uri()}" alt="{html.escape(nume)}"></figure>'


def corp_html(text, folder):
    linii = text.splitlines()
    out, i, in_exercitii = [], 0, False
    while i < len(linii):
        l = linii[i]
        s = l.strip()
        if s.startswith("<!-- exercitii:start"):
            out.append('<div class="exercitii">')
            in_exercitii = True
            i += 1
            continue
        if s.startswith("<!-- exercitii:end"):
            out.append("</div>")
            in_exercitii = False
            i += 1
            continue
        if s.startswith("<!--") or not s or s == NOTA_GENERATOR:
            i += 1
            continue
        if s.startswith("```"):
            j = i + 1
            while j < len(linii) and not linii[j].strip().startswith("```"):
                j += 1
            out.append("<pre>" + bare(html.escape("\n".join(linii[i + 1:j]))) + "</pre>")
            i = j + 1
            continue
        m = re.match(r"^(#{2,4})\s+(.*)$", s)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            i += 1
            continue
        m = re.match(r"^!\[\[([^\]|]+)(?:\|[^\]]*)?\]\]$", s)
        if m:
            out.append(imagine(m.group(1), folder))
            i += 1
            continue
        if s.startswith("|"):
            j = i
            while j < len(linii) and linii[j].strip().startswith("|"):
                j += 1
            out.append(tabel(linii[i:j]))
            i = j
            continue
        if ELEMENT_LISTA.match(l):
            j = i
            while j < len(linii) and linii[j].strip() and (ELEMENT_LISTA.match(linii[j]) or linii[j][:1].isspace()):
                j += 1
            out.append(lista(linii[i:j]))
            i = j
            continue
        j = i
        while j < len(linii) and linii[j].strip() and not re.match(r"^(#|\||```|!\[\[|<!--)", linii[j].strip()) \
                and not ELEMENT_LISTA.match(linii[j]):
            j += 1
        bucata = "<br>".join(inline(x.strip()) for x in linii[i:j])
        clasa = ' class="raspunsuri"' if in_exercitii and s.startswith("**Răspunsuri") else ""
        out.append(f"<p{clasa}>{bucata}</p>")
        i = j
    return "\n".join(out)


def pagina_html(md):
    text = md.read_text(encoding="utf-8")
    linii = text.splitlines()
    titlu = linii[0].lstrip("# ").strip()
    m = re.match(r"^(\d\.\d\d) - (.*?)(?: · ghid de predare)?$", titlu)
    cod, nume = (m.group(1), m.group(2)) if m else ("", titlu)
    rest = "\n".join(linii[1:]).lstrip("\n")
    intro = ""
    if rest.startswith("_"):
        prima, _, rest = rest.partition("\n")
        intro = f'<p class="intro">{inline(prima.strip()[1:-1])}</p>'
    # Folderul ghidului e scurt („Treapta 4”); numele întreg al treptei e la fișele de concept.
    treapta = md.parent.parent.name
    intreg = sorted((AICI.parent / "Concepte").glob(f"{treapta} - *"))
    if intreg:
        treapta = intreg[0].name
    subsol = f"{cod} · {nume} · ghid de predare".replace('"', "'")
    css = CSS.replace("__FONT__", FONT.as_uri()).replace("__SUBSOL__", subsol)
    return f"""<!doctype html>
<html lang="ro"><head><meta charset="utf-8"><title>{html.escape(titlu)}</title><style>{css}</style></head>
<body>
<div class="antet"><div class="eticheta">Matematică vedică · ghid de predare · {html.escape(treapta)}</div>
<h1><span class="cod">{cod}</span>{inline(nume)}</h1></div>
{intro}
{corp_html(rest, md.parent)}
</body></html>"""


def chrome():
    for c in CHROME:
        if c.exists():
            return c
    raise FileNotFoundError("nu găsesc Chrome sau Edge")


def fa_pdf(md, tmp, exe):
    global IMAGINI_TEMP
    IMAGINI_TEMP = tmp / "imagini"
    shutil.rmtree(IMAGINI_TEMP, ignore_errors=True)
    IMAGINI_TEMP.mkdir()
    pagina = tmp / "ghid.html"
    pagina.write_text(pagina_html(md), encoding="utf-8")
    # Chrome nu scrie la căi mai lungi de 260 de caractere (și nici nu spune): scrie în folderul temporar, apoi mutăm.
    temp_pdf = tmp / "ghid.pdf"
    temp_pdf.unlink(missing_ok=True)
    subprocess.run([str(exe), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={tmp / 'profil'}", "--no-first-run",
                    f"--print-to-pdf={temp_pdf}", pagina.as_uri()],
                   check=True, capture_output=True, timeout=120)
    if not temp_pdf.exists() or temp_pdf.stat().st_size < 1000:
        raise RuntimeError(f"Chrome nu a scris PDF-ul pentru {md.name}")
    pdf = md.parent / (md.stem + ".pdf")
    shutil.copyfile(temp_pdf, pdf)
    return pdf


if __name__ == "__main__":
    ghiduri = [pathlib.Path(a).resolve() for a in sys.argv[1:]] or sorted(GHIDURI.rglob("Ghid *.md"))
    exe = chrome()
    with tempfile.TemporaryDirectory() as t:
        tmp = pathlib.Path(t)
        for md in ghiduri:
            pdf = fa_pdf(md, tmp, exe)
            print(f"{pdf.name}")
    print(f"\n{len(ghiduri)} PDF-uri scrise.")
