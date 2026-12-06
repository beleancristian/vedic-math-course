"""Teste pentru 2.11 (înmulțirea de la stânga la dreapta). Rulare: ``python -X utf8 -m unittest test_c_2_11 -q``."""
import re
import unittest

from generator import genereaza


def _numere(e):
    return [int(x) for x in re.findall(r"\d+", e["enunt"])]


def _cifre(x, y):
    return x // 10, x % 10, y // 10, y % 10


class Test_2_11(unittest.TestCase):

    def test_usor_si_oral_ab_ori_c_cu_zeci_de_trecut(self):
        for nivel, hi, n in (("usor", 99, 30), ("oral", 59, 15)):
            for e in genereaza("2.11", nivel, n, seed=3):
                ab, c = _numere(e)
                self.assertTrue(12 <= ab <= hi and ab % 10 and 3 <= c <= 9, e)
                self.assertGreaterEqual((ab % 10) * c, 10, e)
                self.assertNotIn(ab, (25, 75), e)
                # prima parte: primul produs plus zecile celui de-al doilea; apoi unitățile
                prima = (ab // 10) * c + (ab % 10) * c // 10
                self.assertEqual(int(e["raspuns"]), prima * 10 + (ab % 10) * c % 10, e)

    def test_mediu_fara_niciun_transport(self):
        for e in genereaza("2.11", "mediu", 30, seed=3):
            x, y = _numere(e)
            a, b, c, d = _cifre(x, y)
            self.assertTrue(min(a, b, c, d) >= 1 and not {11, 25, 75} & {x, y}, e)
            self.assertTrue(a * d + b * c <= 9 and b * d <= 9, e)
            self.assertEqual(int(e["raspuns"]), x * y, e)

    def test_greu_cele_doua_familii(self):
        familii = {True: 0, False: 0}
        for e in genereaza("2.11", "greu", 30, seed=3):
            x, y = _numere(e)
            a, b, c, d = _cifre(x, y)
            cruce, dreapta = a * d + b * c, b * d
            self.assertTrue(min(a, b, c, d) >= 1 and 11 not in (x, y), e)
            self.assertTrue(cruce >= 10 or dreapta >= 10, e)
            self.assertFalse((a == c and b + d == 10) or (b == d and a + c == 10), e)
            self.assertFalse(x >= 91 and y >= 91, e)
            self.assertFalse({25, 75, 99} & {x, y}, e)
            familii[cruce % 10 + dreapta // 10 >= 10] += 1
            self.assertEqual(int(e["raspuns"]), x * y, e)
        self.assertEqual(familii, {True: 15, False: 15})

    def test_a_doua_privire_din_fisa(self):
        """38 × 29: o singură privire ar da 10 în față; corect e 11 (1102)."""
        from concepte.c_2_11 import a_doua_privire
        self.assertTrue(a_doua_privire(38, 29))
        self.assertFalse(a_doua_privire(47, 36))
        self.assertEqual(6 + (43 + 7) // 10, 11)


if __name__ == "__main__":
    unittest.main()
