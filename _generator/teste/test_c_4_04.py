"""Teste pentru 4.04 - Fracțiile auxiliare. Rulare: ``python -X utf8 -m unittest test_c_4_04 -q``."""
import re
import unittest
from math import gcd

from generator import genereaza
from concepte.c_4_04 import zecimale_auxiliare


def _date(e):
    """(k, d, câte zecimale) din enunț și (cifrele, restul răspunsului)."""
    m = re.fullmatch(r"Primele (\d) zecimale ale lui (\d+)/(\d+), cu (?:fracția|o fracție) ajutătoare", e["enunt"])
    n, k, d = (int(x) for x in m.groups())
    cifre = re.match(r"(\d+) \(", e["raspuns"]).group(1)
    return k, d, n, cifre


def _zecimale_lungi(k, d, n):
    return str(k * 10 ** n // d).zfill(n)


class Test_4_04(unittest.TestCase):
    """Tipul 1 (numitor terminat în 9), tipul 2 (terminat în 1), numitori aduși la 9."""

    def test_procedura_auxiliara_da_zecimalele_adevarate(self):
        for d in (19, 29, 39, 49, 59, 69, 79, 89, 21, 31, 41, 51, 61, 71, 81, 91):
            for k in range(1, d):
                self.assertEqual(zecimale_auxiliare(k, d, 30), _zecimale_lungi(k, d, 30), (k, d))

    def _verifica(self, nivel):
        out = []
        for e in genereaza("4.04", nivel, 30, seed=3):
            k, d, n, cifre = _date(e)
            self.assertTrue(1 <= k < d and gcd(k, d) == 1, e)
            self.assertEqual(cifre, _zecimale_lungi(k, d, n), e)
            out.append((k, d, n, e))
        return out

    def test_usor_tipul_1_ekadhika_mic(self):
        numitori = set()
        for k, d, n, e in self._verifica("usor"):
            self.assertEqual(n, 4, e)
            self.assertIn(d, (39, 49, 59), e)
            self.assertIn(f"fracția ajutătoare {k // 10},{k % 10}/{(d + 1) // 10})", e["raspuns"], e)
            numitori.add(d)
        self.assertEqual(numitori, {39, 49, 59})

    def test_mediu_tipul_1_mare_si_tipul_2(self):
        tipuri = set()
        for k, d, n, e in self._verifica("mediu"):
            self.assertEqual(n, 4, e)
            if d % 10 == 9:
                tipuri.add(1)
                self.assertIn(d, (69, 79, 89), e)
            else:
                tipuri.add(2)
                self.assertIn(d, (21, 31, 41, 51), e)
                self.assertIn(f"fracția ajutătoare {(k - 1) // 10},{(k - 1) % 10}/{(d - 1) // 10})", e["raspuns"], e)
        self.assertEqual(tipuri, {1, 2})

    def test_greu_numitor_adus_la_9(self):
        numitori = set()
        for k, d, n, e in self._verifica("greu"):
            self.assertEqual(n, 6, e)
            self.assertIn(d, (7, 13, 23), e)
            m = {7: 7, 13: 3, 23: 3}[d]
            self.assertIn(f"întâi {m * k}/{m * d},", e["raspuns"], e)
            self.assertEqual((m * d) % 10, 9, e)
            numitori.add(d)
        self.assertEqual(numitori, {7, 13, 23})

    def test_oral_ekadhika_si_inmultitorul(self):
        familii = set()
        for e in genereaza("4.04", "oral", 15, seed=3):
            d = int(re.search(r"\d+", e["enunt"]).group(0))
            if e["enunt"].startswith("Ekādhika"):
                familii.add("ekadhika")
                self.assertTrue(d % 10 == 9 and d != 99 and 19 <= d <= 189, e)
                self.assertEqual(int(e["raspuns"]), (d + 1) // 10, e)
            else:
                familii.add("inmultitor")
                m = int(e["raspuns"].split()[0])
                self.assertEqual((d * m) % 10, 9, e)
                self.assertIn(m, (3, 7), e)
        self.assertEqual(familii, {"ekadhika", "inmultitor"})


if __name__ == "__main__":
    unittest.main()
