"""Teste pentru 2.04 - Înmulțirea cu 12-19."""
import re
import unittest

from generator import genereaza


def _factori(e):
    return tuple(int(x) for x in re.fullmatch(r"(\d+) × (\d+)", e["enunt"]).groups())


def _de_la_stanga(a, m):
    """Metoda fișei: bucățile (prima cifră, cifră × d + vecinul din dreapta, ultima × d), strânse cu „ori 10, plus”."""
    d = m % 10
    c = [0] + [int(x) for x in str(a)] + [0]
    bucati = [c[j] * d + c[j + 1] for j in range(len(c) - 1)]
    total = 0
    for b in bucati:
        total = total * 10 + b
    return total


class Test_2_04(unittest.TestCase):

    def _verifica(self, e, a, m):
        self.assertEqual(int(e["raspuns"]), a * m, e)
        self.assertEqual(_de_la_stanga(a, m), a * m, e)
        self.assertNotEqual(a % 10, 0, e)
        self.assertNotEqual(a, 11, e)

    def test_usor_si_oral_ori_12(self):
        for nivel, hi, n in (("usor", 99, 30), ("oral", 49, 15)):
            for e in genereaza("2.04", nivel, n, seed=3):
                a, m = _factori(e)
                self.assertEqual(m, 12, e)
                self.assertTrue(12 <= a <= hi, e)
                self._verifica(e, a, m)

    def test_mediu_doua_cifre_ori_13_19_fara_perechile_2_06(self):
        inmultitori = set()
        for e in genereaza("2.04", "mediu", 30, seed=3):
            a, m = _factori(e)
            inmultitori.add(m)
            self.assertTrue(13 <= m <= 19 and 12 <= a <= 99, e)
            self.assertFalse(a // 10 == m // 10 and a % 10 + m % 10 == 10, e)
            self._verifica(e, a, m)
        self.assertGreaterEqual(len(inmultitori), 4)

    def test_greu_trei_cifre_ori_13_19(self):
        for e in genereaza("2.04", "greu", 30, seed=3):
            a, m = _factori(e)
            self.assertTrue(13 <= m <= 19 and 101 <= a <= 999, e)
            self._verifica(e, a, m)


if __name__ == "__main__":
    unittest.main()
