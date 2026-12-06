"""Teste pentru 4.11 (rădăcina pătrată generală). Rulare: ``python -X utf8 -m unittest test_c_4_11 -q``."""
import math
import re
import unittest

from aritmetica import evalueaza
from generator import genereaza


class Test_4_11(unittest.TestCase):
    """Rădăcina pătrată generală (Vargamūla)."""

    def _patrate(self, nivel, lo, hi, cifre):
        for e in genereaza("4.11", nivel, 30, seed=3):
            N = int(re.fullmatch(r"√(\d+)", e["enunt"]).group(1))
            r = math.isqrt(N)
            self.assertEqual(r * r, N, e)
            self.assertTrue(lo <= r <= hi and r % 10, e)
            self.assertEqual(len(str(N)), cifre, e)
            self.assertEqual(int(e["raspuns"]), r, e)

    def test_usor_patrate_de_patru_cifre(self):
        self._patrate("usor", 32, 99, 4)

    def test_mediu_patrate_de_cinci_cifre(self):
        self._patrate("mediu", 101, 316, 5)

    def test_greu_o_zecimala_rotunjit_in_jos(self):
        for e in genereaza("4.11", "greu", 30, seed=3):
            m = re.fullmatch(r"√(\d+) cu o zecimală, rotunjit în jos", e["enunt"])
            self.assertIsNotNone(m, e)
            N = int(m.group(1))
            self.assertTrue(1000 <= N <= 9999 and math.isqrt(N) ** 2 != N, e)
            self.assertIsNone(evalueaza(e["enunt"]), e)  # nu se compară cu valoarea exactă
            intreg, zecimala = e["raspuns"].split(",")
            x = int(intreg) * 10 + int(zecimala)
            self.assertTrue(x * x <= 100 * N < (x + 1) ** 2, e)
            self.assertNotEqual(zecimala, "0", e)
            self.assertEqual(len(zecimala), 1, e)

    def test_oral_prima_cifra_si_impartitorul(self):
        familii = set()
        for e in genereaza("4.11", "oral", 15, seed=3):
            N = int(re.search(r"\d+", e["enunt"]).group(0))
            self.assertTrue(1000 <= N <= 9999, e)
            a = math.isqrt(N) // 10
            if e["enunt"].startswith("Prima cifră"):
                familii.add("prima")
                self.assertEqual(int(e["raspuns"]), a, e)
            else:
                familii.add("impartitor")
                self.assertEqual(int(e["raspuns"]), 2 * a, e)
        self.assertEqual(familii, {"prima", "impartitor"})


if __name__ == "__main__":
    unittest.main()
