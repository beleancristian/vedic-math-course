"""Teste pentru 3.07 - Împărțirea directă. Rulare: ``python -X utf8 -m unittest test_c_3_07 -q``."""
import re
import unittest

from generator import genereaza
from concepte.c_3_07 import imparte_direct, imparte_negativ


def _impartire(e):
    """(deîmpărțit, divizor, cât, rest) din enunț și răspuns."""
    n, d = map(int, re.search(r"(\d+) ÷ (\d+)$", e["enunt"]).groups())
    q, r = map(int, re.fullmatch(r"(\d+) rest (\d+)", e["raspuns"]).groups())
    return n, d, q, r


class Test_3_07(unittest.TestCase):
    """Împărțirea directă („giuvaierul coroanei")."""

    def test_raspunsul_e_catul_si_restul(self):
        for nivel in ("usor", "mediu", "greu", "oral"):
            for e in genereaza("3.07", nivel, 15 if nivel == "oral" else 30, seed=3):
                n, d, q, r = _impartire(e)
                self.assertEqual((q, r), divmod(n, d), e)
                self.assertTrue(e["enunt"].startswith("Câtul și restul"), e)

    def test_drumul_vedic_da_acelasi_rezultat(self):
        for d in list(range(11, 100)) + list(range(101, 130)):
            if d % 10 == 0:
                continue
            for n in range(d, 60000, 97):
                q, r, _, _ = imparte_direct(n, d)
                self.assertEqual((q, r), divmod(n, d), (n, d))
                neg = imparte_negativ(n, d) if d < 100 and d % 10 >= 6 else None
                if neg:
                    self.assertEqual(neg[:2], divmod(n, d), (n, d))

    def test_usor_si_oral_fara_corectii(self):
        for nivel, lo, hi, dmax, qmin in (("usor", 100, 999, 25, 11), ("oral", 20, 999, 15, 2)):
            for e in genereaza("3.07", nivel, 15 if nivel == "oral" else 30, seed=3):
                n, d, q, _ = _impartire(e)
                self.assertTrue(lo <= n <= hi and 11 <= d <= dmax and 1 <= d % 10 <= 5, e)
                self.assertEqual(imparte_direct(n, d)[2], 0, e)
                self.assertTrue(q >= qmin and q != 10, e)

    def test_mediu_indicator_mic_si_o_corectie_la_jumatate(self):
        corectii = []
        for e in genereaza("3.07", "mediu", 30, seed=3):
            n, d, q, _ = _impartire(e)
            self.assertTrue(1000 <= n <= 9999 and 31 <= d <= 79 and 1 <= d % 10 <= 6 and q >= 10, e)
            corectii.append(imparte_direct(n, d)[2])
        self.assertTrue(set(corectii) == {0, 1} and corectii.count(1) == 15, corectii)

    def test_greu_cele_trei_familii(self):
        familii = set()
        for e in genereaza("3.07", "greu", 30, seed=3):
            n, d, q, _ = _impartire(e)
            if "scris" in e["enunt"]:
                familii.add("negativ")
                self.assertTrue(27 <= d <= 89 and d % 10 >= 7 and q >= 10, e)
                self.assertIsNotNone(imparte_negativ(n, d), e)
                self.assertIn(f"scris {d // 10 + 1} {10 - d % 10}\u0304", e["enunt"])
            elif d > 100:
                familii.add("trei_cifre")
                self.assertTrue(101 <= d <= 129 and d % 10 and 1000 <= n <= 99999, e)
                self.assertLessEqual(imparte_direct(n, d)[2], 1, e)
            else:
                familii.add("cinci_cifre")
                self.assertTrue(21 <= d <= 69 and 1 <= d % 10 <= 6 and 10000 <= n <= 99999, e)
                self.assertLessEqual(imparte_direct(n, d)[2], 2, e)
        self.assertEqual(familii, {"negativ", "trei_cifre", "cinci_cifre"})


if __name__ == "__main__":
    unittest.main()
