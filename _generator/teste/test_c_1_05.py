"""Teste pentru 1.05 (dublarea și înjumătățirea). Rulare: ``python -X utf8 -m unittest test_c_1_05 -q``."""
import re
import unittest

from generator import genereaza


class Test_1_05(unittest.TestCase):
    """Proporțional: dublul, jumătatea, ×4, ÷4, ×8, ÷8."""

    def _dublu_sau_jumatate(self, nivel, n, lo_d, hi_d, lo_j, hi_j):
        familii = set()
        for e in genereaza("1.05", nivel, n, seed=3):
            m = re.fullmatch(r"(Dublul|Jumătatea) lui (\d+)", e["enunt"])
            self.assertIsNotNone(m, e)
            a = int(m.group(2))
            self.assertNotEqual(a % 10, 0, e)
            if m.group(1) == "Dublul":
                familii.add("dublu")
                self.assertTrue(lo_d <= a <= hi_d, e)
                self.assertEqual(e["raspuns"], str(2 * a), e)
            else:
                familii.add("jumatate")
                self.assertTrue(lo_j <= a <= hi_j and a % 2 == 0, e)
                self.assertEqual(e["raspuns"], str(a // 2), e)
        return familii

    def test_usor_dublu_de_doua_cifre_si_jumatate_pana_la_198(self):
        self.assertEqual(self._dublu_sau_jumatate("usor", 30, 13, 99, 20, 198), {"dublu", "jumatate"})

    def test_mediu_la_trei_cifre(self):
        self.assertEqual(self._dublu_sau_jumatate("mediu", 30, 101, 999, 102, 998), {"dublu", "jumatate"})

    def test_oral_doar_dublul_pana_la_50(self):
        self.assertEqual(self._dublu_sau_jumatate("oral", 15, 11, 50, 0, 0), {"dublu"})

    def test_greu_cele_patru_familii_cu_cat_de_doua_cifre(self):
        familii = set()
        for e in genereaza("1.05", "greu", 40, seed=3):
            m = re.fullmatch(r"(\d+) ([×÷]) (\d+)", e["enunt"])
            self.assertIsNotNone(m, e)
            a, op, k = int(m.group(1)), m.group(2), int(m.group(3))
            self.assertIn(k, (4, 8), e)
            familii.add(op + str(k))
            q = a if op == "×" else a // k
            if op == "÷":
                self.assertEqual(a % k, 0, e)
            self.assertTrue(13 <= q <= 99 and q % 10, e)
            self.assertEqual(int(e["raspuns"]), a * k if op == "×" else a // k, e)
        self.assertEqual(familii, {"×4", "×8", "÷4", "÷8"})


if __name__ == "__main__":
    unittest.main()
