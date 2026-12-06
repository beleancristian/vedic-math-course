"""Teste pentru 4.01 - Numerele cu bară. Rulare: ``python -X utf8 -m unittest test_c_4_01 -q``."""
import re
import unittest

from generator import genereaza

BARA = "̄"


def _cifre(text):
    """Citește un număr cu bare scris ca "5 6̄ 5̄" -> [5, -6, -5] (independent de modulul conceptului)."""
    return [-int(t[:-1]) if t.endswith(BARA) else int(t) for t in text.split()]


def _valoare(cifre):
    v = 0
    for c in cifre:
        v = v * 10 + c
    return v


class Test_4_01(unittest.TestCase):
    """Numerele cu bară."""

    def test_usor_scrie_si_citeste(self):
        familii = set()
        for e in genereaza("4.01", "usor", 30, seed=3):
            m = re.fullmatch(r"Scrie cu bară: (\d+)", e["enunt"])
            if m:
                familii.add("scrie")
                a = int(m.group(1))
                self.assertTrue(16 <= a <= 89 and a % 10 >= 6, e)
                c = _cifre(e["raspuns"])
                self.assertTrue(len(c) == 2 and c[1] < 0 and _valoare(c) == a, e)
            else:
                familii.add("citeste")
                c = _cifre(re.fullmatch(r"Ce număr e (.+)\?", e["enunt"]).group(1))
                self.assertTrue(2 <= c[0] <= 9 and -4 <= c[1] <= -1, e)
                self.assertEqual(int(e["raspuns"]), _valoare(c), e)
        self.assertEqual(familii, {"scrie", "citeste"})

    def _scadere(self, e, cifre, minim_negative):
        a, b = map(int, re.search(r"(\d+) − (\d+)$", e["enunt"]).groups())
        forma, normal = e["raspuns"].split(", adică ")
        c = _cifre(forma)
        sa, sb = str(a), str(b).zfill(len(str(a)))
        self.assertEqual(len(sa), cifre, e)
        self.assertEqual(c, [int(x) - int(y) for x, y in zip(sa, sb)], e)
        self.assertTrue(c[0] > 0 and sum(v < 0 for v in c[1:]) >= minim_negative, e)
        self.assertEqual(_valoare(c), a - b, e)
        self.assertEqual(int(normal), a - b, e)
        return a

    def test_mediu_scadere_pe_coloane(self):
        for e in genereaza("4.01", "mediu", 30, seed=3):
            self._scadere(e, 3, 1)

    def test_greu_cele_trei_familii(self):
        familii, mii_rotunde = set(), 0
        for e in genereaza("4.01", "greu", 30, seed=3):
            if e["enunt"].startswith("Scade"):
                familii.add("scadere")
                mii_rotunde += self._scadere(e, 4, 2) % 1000 == 0
            elif e["enunt"].startswith("Scrie fără cifre mari"):
                familii.add("fara_mari")
                n = int(e["enunt"].rsplit(" ", 1)[1])
                c = _cifre(e["raspuns"])
                t = str(n)
                self.assertTrue(int(t[0]) <= 4 and sum(int(x) >= 6 for x in t) >= 2, e)
                for k in range(1, len(t)):
                    if int(t[k]) >= 6 and int(t[k - 1]) < 6:
                        self.assertLessEqual(int(t[k - 1]), 4, e)
                self.assertEqual(_valoare(c), n, e)
                self.assertTrue(all(abs(v) <= 5 for v in c), e)
            else:
                familii.add("citeste")
                c = _cifre(re.fullmatch(r"Ce număr e (.+)\?", e["enunt"]).group(1))
                self.assertTrue(len(c) == 4 and c[0] >= 2 and sum(v < 0 for v in c) == 2, e)
                self.assertTrue(all(1 <= abs(v) <= 5 for v in c[1:]), e)
                self.assertEqual(int(e["raspuns"]), _valoare(c), e)
        self.assertEqual(familii, {"scadere", "fara_mari", "citeste"})
        self.assertGreaterEqual(mii_rotunde, 3)

    def test_oral_citeste(self):
        for e in genereaza("4.01", "oral", 15, seed=3):
            c = _cifre(re.fullmatch(r"Ce număr e (.+)\?", e["enunt"]).group(1))
            self.assertTrue(2 <= c[0] <= 9 and -5 <= c[1] <= -1, e)
            self.assertEqual(int(e["raspuns"]), _valoare(c), e)


if __name__ == "__main__":
    unittest.main()
