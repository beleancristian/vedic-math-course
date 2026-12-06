"""Teste pentru 5.08 - Codul numeric vedic (Kaṭapayādi). Rulare: ``python -X utf8 -m unittest test_c_5_08 -q``.

Verificarea e independentă de generator: testul are propriul tabel (scris din nou, pe rânduri, ca în fișă)
și propriul cititor de silabe. Decodarea se verifică direct, codarea prin decodarea exemplului din răspuns.
"""
import re
import unicodedata
import unittest

from generator import genereaza

# Rândurile tabelului clasic: ka-ṅa, ca-ña, ṭa-ṇa, ta-na, pa-ma, ya-ha.
RANDURI = [
    (["k", "kh", "g", "gh", "ṅ"], 1),      # 1, 2, 3, 4, 5
    (["c", "ch", "j", "jh", "ñ"], 6),      # 6, 7, 8, 9, 0
    (["ṭ", "ṭh", "ḍ", "ḍh", "ṇ"], 1),      # 1..5
    (["t", "th", "d", "dh", "n"], 6),      # 6, 7, 8, 9, 0
    (["p", "ph", "b", "bh", "m"], 1),      # 1..5
    (["y", "r", "l", "v", "ś", "ṣ", "s", "h"], 1),  # 1..8
]
COD = {}
for litere, start in RANDURI:
    for k, lit in enumerate(litere):
        COD[lit] = (start + k) % 10
VOCALE = sorted(["a", "ā", "i", "ī", "u", "ū", "e", "o", "ai", "au", "ṛ"], key=len, reverse=True)


def cifra(silaba):
    s = unicodedata.normalize("NFC", silaba)
    v = next(v for v in VOCALE if s.endswith(v))
    grup = s[: len(s) - len(v)]
    if not grup:
        return 0
    ultima = None
    while grup:
        # consoana cu h (kh, dh...) se citește întreagă
        lit = grup[:2] if grup[:2] in COD else grup[:1]
        assert lit in COD, silaba
        ultima, grup = lit, grup[len(lit):]
    return COD[ultima]


def decodeaza(cuvant):
    return "".join(str(cifra(s)) for s in cuvant.split("-"))


CUVANT = r"([^\s?.:,„”()]+(?:-[^\s?.:,„”()]+)+)"


class Test_5_08(unittest.TestCase):
    """Codul numeric vedic."""

    def test_tabelul_testului(self):
        self.assertEqual(len(COD), 33)
        self.assertEqual(decodeaza("go-pī-bhā-gya-ma-dhu-vrā-ta"), "31415926")   # începutul versului din fișă
        self.assertEqual(decodeaza("ka-pa"), "11")
        self.assertEqual(decodeaza("ma-ma"), "55")

    def test_usor_decodare_cu_consoane_simple(self):
        for e in genereaza("5.08", "usor", 30, seed=5):
            c = re.search(CUVANT, e["enunt"]).group(1)
            self.assertEqual(len(c.split("-")), 3, e)
            # fiecare silabă: o singură consoană fără semn (ha e voie; kha, dha nu), apoi o vocală scurtă
            self.assertTrue(all(re.fullmatch(r"[kpyrgblvmctsjdhn][aiueo]", s) for s in c.split("-")), e)
            self.assertEqual(decodeaza(c), e["raspuns"], e)
            self.assertNotEqual(e["raspuns"][0], "0", e)

    def test_mediu_decodare_si_codare(self):
        familii = set()
        for e in genereaza("5.08", "mediu", 30, seed=5):
            if e["enunt"].startswith("Scrie"):
                familii.add("codare")
                n = re.search(r"\d+", e["enunt"]).group(0)
                exemplu = re.search(r"de exemplu " + CUVANT, e["raspuns"]).group(1)
                self.assertEqual(decodeaza(exemplu), n, e)
            else:
                familii.add("decodare")
                c = re.search(CUVANT, e["enunt"]).group(1)
                self.assertEqual(len(c.split("-")), 4, e)
                self.assertEqual(decodeaza(c), e["raspuns"], e)
        self.assertEqual(familii, {"codare", "decodare"})

    def test_greu_lipite_aritmetica_si_greseala(self):
        familii = set()
        for e in genereaza("5.08", "greu", 30, seed=5):
            t = e["enunt"]
            if t.startswith("Ce număr"):
                familii.add("lipite")
                c = re.search(CUVANT, t).group(1)
                silabe = c.split("-")
                self.assertEqual(len(silabe), 5, e)
                self.assertEqual(decodeaza(c), e["raspuns"], e)
                # măcar o silabă are două consoane (după ce se taie vocala)
                def consoane(s):
                    v = next(v for v in VOCALE if s.endswith(v))
                    g, k = s[: len(s) - len(v)], 0
                    while g:
                        g = g[2:] if g[:2] in COD else g[1:]
                        k += 1
                    return k
                self.assertTrue(any(consoane(s) >= 2 for s in silabe), e)
            elif t.startswith("Numărul"):
                familii.add("greseala")
                n = re.search(r"\d+", t).group(0)
                c = re.search(CUVANT, t).group(1)
                gresite = [s for s, d in zip(c.split("-"), n) if str(cifra(s)) != d]
                self.assertEqual(len(gresite), 1, e)
                self.assertTrue(e["raspuns"].startswith(gresite[0] + " "), e)
            else:
                familii.add("aritmetica")
                m = re.match(CUVANT + r" ([+−]) " + CUVANT, t)
                a, semn, b = int(decodeaza(m.group(1))), m.group(2), int(decodeaza(m.group(3)))
                r = a + b if semn == "+" else a - b
                self.assertGreaterEqual(r, 10, e)
                self.assertEqual(int(re.match(r"\d+", e["raspuns"]).group(0)), r, e)
                exemplu = re.search(r"de exemplu " + CUVANT, e["raspuns"]).group(1)
                self.assertEqual(int(decodeaza(exemplu)), r, e)
        self.assertEqual(familii, {"lipite", "aritmetica", "greseala"})

    def test_oral_cifra_silabei_si_silaba_cifrei(self):
        for e in genereaza("5.08", "oral", 15, seed=5):
            m = re.search(r"„(.+)”", e["enunt"])
            if m:
                self.assertEqual(str(cifra(m.group(1))), e["raspuns"], e)
            else:
                d = int(re.search(r"\d", e["enunt"]).group(0))
                optiuni = re.findall(r"([^\s,]+a)(?:,| \()", e["raspuns"].split("din ", 1)[1])
                self.assertTrue(optiuni, e)
                self.assertTrue(all(cifra(s) == d for s in optiuni), e)
                self.assertEqual(sorted(optiuni), sorted(lit + "a" for lit, v in COD.items() if v == d), e)


if __name__ == "__main__":
    unittest.main()
