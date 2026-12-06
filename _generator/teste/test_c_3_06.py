"""Teste pentru 3.06 - Divizor peste bază. Rulare: ``python -X utf8 -m unittest test_c_3_06 -q``."""
import re
import unittest

from generator import genereaza
from concepte.c_3_06 import transpune, curat


def _impartire(e):
    n, d = map(int, re.search(r"(\d+) ÷ (\d+)$", e["enunt"]).groups())
    q, r = map(int, re.fullmatch(r"(\d+) rest (\d+)", e["raspuns"]).groups())
    return n, d, q, r


class Test_3_06(unittest.TestCase):
    """Divizor peste bază (Transpune și aplică)."""

    def test_drumul_vedic_se_potriveste(self):
        for d in list(range(101, 126)) + list(range(1001, 1013)):
            for n in range(d, 200000, 211):
                _, _, q, r = transpune(n, d)
                self.assertEqual(q * d + r, n, (n, d))

    def test_raspunsul_e_catul_si_restul(self):
        for nivel in ("usor", "mediu", "greu", "oral"):
            for e in genereaza("3.06", nivel, 15 if nivel == "oral" else 30, seed=3):
                if "÷" in e["enunt"]:
                    n, d, q, r = _impartire(e)
                    self.assertEqual((q, r), divmod(n, d), e)

    def test_usor_curat(self):
        for e in genereaza("3.06", "usor", 30, seed=3):
            n, d, q, _ = _impartire(e)
            self.assertTrue(1000 <= n <= 9999 and 101 <= d <= 112 and d != 110, e)
            self.assertTrue(curat(n, d) and q >= 11 and q % 10, e)

    def test_mediu_cele_doua_familii(self):
        familii = set()
        for e in genereaza("3.06", "mediu", 30, seed=3):
            n, d, q, _ = _impartire(e)
            self.assertGreaterEqual(q, 11, e)
            if d > 1000:
                familii.add("mie")
                self.assertTrue(10000 <= n <= 999999 and d <= 1012 and curat(n, d), e)
            else:
                familii.add("rest_negativ")
                cat, _, cat_brut, rest = transpune(n, d)
                self.assertTrue(101 <= d <= 112 and all(0 <= v <= 9 for v in cat) and -d <= rest < 0, e)
                self.assertEqual(cat_brut - 1, q, e)
        self.assertEqual(familii, {"mie", "rest_negativ"})

    def test_greu_are_ce_corecta(self):
        for e in genereaza("3.06", "greu", 30, seed=3):
            n, d, q, _ = _impartire(e)
            self.assertTrue(113 <= d <= 125 and d != 120 and 1000 <= n <= 99999 and q >= 11, e)
            cat, rest_col, cat_brut, rest = transpune(n, d)
            self.assertTrue(all(-9 <= v <= 9 for v in cat), e)
            self.assertTrue(min(cat + rest_col) < 0 or not 0 <= rest < d, e)
            self.assertLessEqual(abs(cat_brut - q), 1, e)

    def test_oral_surplusul_si_impartiri_mici(self):
        familii = set()
        for e in genereaza("3.06", "oral", 15, seed=3):
            m = re.fullmatch(r"Cu cât e (\d+) peste 100 și cum îl scrii cu bare\?", e["enunt"])
            if m:
                familii.add("surplus")
                d = int(m.group(1))
                s = d - 100
                self.assertTrue(e["raspuns"].startswith(f"cu {s}; "), e)
                bare = e["raspuns"].split("; ")[1].split()
                self.assertEqual(len(bare), 2, e)
                self.assertEqual(bare[0], "0" if s < 10 else f"{s // 10}̄", e)
                self.assertEqual(bare[1], f"{s % 10}̄", e)
            else:
                familii.add("impartire")
                n, d, q, _ = _impartire(e)
                self.assertTrue(100 <= n <= 999 and 101 <= d <= 112 and q >= 2 and curat(n, d), e)
        self.assertEqual(familii, {"surplus", "impartire"})


if __name__ == "__main__":
    unittest.main()
