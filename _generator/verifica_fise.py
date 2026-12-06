"""Verifică fișele de concept din ``Concepte/``.

Pentru fiecare fișă raportează:
- secțiunile lipsă sau în altă ordine față de ``_sablon-fisa.md``;
- egalitățile simple greșite (``38 + 7 = 38 + 10 − 3 = 45`` e evaluată bucată cu bucată; fracțiile ``2/3 + 4/5 = 22/15`` la fel;
  bucățile din expresii cu litere, ca ``3x + 5 = 20``, sunt sărite);
- dash lung (— sau –), interzis în textele noastre;
- blocul de exerciții lipsă sau gol;
- numele fișierului care nu începe cu codul (``1.04 - ...``).

Liniile cu notația vedică pe bucăți (``91 \\| 18``) sunt sărite la egalități; ele se verifică de mână.
Iese cu cod 1 dacă a găsit ceva. Rulare: ``python -X utf8 verifica_fise.py`` din acest folder.
"""
import pathlib
import re
import sys

from aritmetica import evalueaza

AICI = pathlib.Path(__file__).resolve().parent
RADACINA = AICI.parent
CONCEPTE = RADACINA / "Concepte"
SABLON = CONCEPTE / "_sablon-fisa.md"

SECTIUNI = [l.strip() for l in SABLON.read_text(encoding="utf-8").splitlines() if re.match(r"^## \d+\. ", l)]
CLASA = r"\d\s+\-−×÷·().,²³√∛=/"
SEGMENT = re.compile(rf"[{CLASA}]+")


def egalitati_gresite(text):
    """Listează (linie, segment, valori) pentru lanțurile de egalități care nu se potrivesc."""
    probleme = []
    for nr, linie in enumerate(text.splitlines(), 1):
        if "\\|" in linie:
            continue
        # Marcajul de listă („1. ", „- ") nu face parte din calcul: fără asta, „1. 38 + 7 = 45" ar fi citit ca „1.38 + 7".
        linie = re.sub(r"^\s*(?:\d+[.)]|[-*])\s+", "", linie)
        bucati = linie.split(" | ") if linie.startswith("|") else [linie]
        for bucata in bucati:
            for m in SEGMENT.finditer(bucata):
                seg = m.group(0)
                if "=" not in seg:
                    continue
                # O bucată dintr-o expresie cu litere (3x + 5 = 20, x + 5 = 20) nu e o egalitate numerică:
                # sare segmentele care încep cu un semn sau se lipesc de o literă.
                if seg.strip()[:1] in "+-−×÷·=/" or (seg[-1:].isdigit() and bucata[m.end():m.end() + 1].isalpha()):
                    continue
                parti = [p for p in seg.split("=") if p.strip(" .,;:")]
                if len(parti) < 2:
                    continue
                valori = [evalueaza(p) for p in parti]
                if any(v is None for v in valori):
                    continue
                ref = valori[0]
                if any(abs(v - ref) > 1e-6 * max(1.0, abs(ref)) for v in valori[1:]):
                    probleme.append((nr, seg.strip(), valori))
    return probleme


def verifica(path):
    raport = []
    text = path.read_text(encoding="utf-8")
    if not re.match(r"^\d\.\d\d - ", path.name):
        raport.append("numele fișierului nu începe cu codul (de exemplu `1.04 - ...`)")
    gasite = [l.strip() for l in text.splitlines() if re.match(r"^## \d+\. ", l)]
    if gasite != SECTIUNI:
        lipsa = [s for s in SECTIUNI if s not in gasite]
        in_plus = [s for s in gasite if s not in SECTIUNI]
        raport.append("secțiuni: " + "; ".join(filter(None, [
            f"lipsă {lipsa}" if lipsa else "",
            f"în plus {in_plus}" if in_plus else "",
            "ordine diferită de șablon" if not lipsa and not in_plus else ""])))
    for nr, linie in enumerate(text.splitlines(), 1):
        if "—" in linie or "–" in linie:
            raport.append(f"linia {nr}: dash lung")
    m = re.search(r"<!-- exercitii:start cod=([\d.]+) seed=(\d+) -->(.*?)<!-- exercitii:end -->", text, re.S)
    if not m:
        raport.append("lipsește blocul de exerciții cu markere")
    else:
        if "### " not in m.group(3):
            raport.append("blocul de exerciții e gol (rulează randare.py)")
        if not path.name.startswith(m.group(1) + " "):
            raport.append(f"codul din marker ({m.group(1)}) nu e cel din numele fișierului")
    for nr, seg, valori in egalitati_gresite(text):
        raport.append(f"linia {nr}: egalitate greșită `{seg}` -> {valori}")
    return raport


def verifica_ghid(path):
    """Ghidurile de predare nu au tiparul fișei; se verifică blocul de exerciții, dash-ul lung și calculele."""
    raport = []
    text = path.read_text(encoding="utf-8")
    for nr, linie in enumerate(text.splitlines(), 1):
        if "—" in linie or "–" in linie:
            raport.append(f"linia {nr}: dash lung")
    m = re.search(r"<!-- exercitii:start cod=([\d.]+) seed=(\d+) -->(.*?)<!-- exercitii:end -->", text, re.S)
    if not m or "### " not in m.group(3):
        raport.append("blocul de exerciții lipsește sau e gol (rulează randare.py)")
    elif not path.name.startswith("Ghid " + m.group(1) + " "):
        raport.append(f"codul din marker ({m.group(1)}) nu e cel din numele fișierului")
    for nr, seg, valori in egalitati_gresite(text):
        raport.append(f"linia {nr}: egalitate greșită `{seg}` -> {valori}")
    return raport


if __name__ == "__main__":
    fise = sorted(CONCEPTE.rglob("[1-5].*.md")) if CONCEPTE.exists() else []
    fise = [f for f in fise if not f.name.startswith("00 ")]
    total = 0
    for f in fise:
        r = verifica(f)
        if r:
            total += len(r)
            print(f"\n{f.name}")
            for linie in r:
                print(f"  - {linie}")
    ghiduri = sorted((RADACINA / "Ghiduri de predare").rglob("Ghid *.md"))
    for g in ghiduri:
        r = verifica_ghid(g)
        if r:
            total += len(r)
            print(f"\n{g.name}")
            for linie in r:
                print(f"  - {linie}")
    print(f"\n{len(fise)} fișe și {len(ghiduri)} ghiduri verificate, {total} probleme.")
    sys.exit(1 if total else 0)
