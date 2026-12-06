"""Teste pentru 2.02 - Înmulțirea cu 11 și cu 111, 22, 33."""
import re
import unittest

from generator import genereaza


def _factori(e):
    return tuple(int(x) for x in re.fullmatch(r"(\d+) × (\d+)", e["enunt"]).groups())


def _cifre(n):
    return [int(c) for c in str(n)]


def _transport(n):
    c = _cifre(n)
    return any(c[j] + c[j + 1] >= 10 for j in range(len(c) - 1))


class Test_2_02(unittest.TestCase):

    def _verifica(self, e, a, m):
        self.assertEqual(int(e["raspuns"]), a * m, e)
        self.assertNotEqual(a % 10, 0, e)

    def test_usor_si_oral_doua_cifre_fara_transport(self):
        for nivel, n in (("usor", 30), ("oral", 15)):
            for e in genereaza("2.02", nivel, n, seed=3):
                a, m = _factori(e)
                self.assertEqual(m, 11, e)
                self.assertTrue(12 <= a <= 99 and not _transport(a), e)
                self._verifica(e, a, m)

    def test_mediu_transport_la_doua_cifre_sau_trei_cifre_fara(self):
        familii = set()
        for e in genereaza("2.02", "mediu", 30, seed=3):
            a, m = _factori(e)
            self.assertEqual(m, 11, e)
            if a < 100:
                familii.add("doua")
                self.assertTrue(_transport(a), e)
            else:
                familii.add("trei")
                self.assertTrue(a <= 999 and not _transport(a), e)
            self._verifica(e, a, m)
        self.assertEqual(familii, {"doua", "trei"})

    def test_greu_cele_trei_familii(self):
        familii = set()
        for e in genereaza("2.02", "greu", 60, seed=3):
            a, m = _factori(e)
            if m == 111:
                familii.add("111")
                self.assertTrue(12 <= a <= 99 or (101 <= a <= 999 and sum(_cifre(a)) <= 9), e)
            elif m == 22:
                familii.add("22")
                self.assertTrue(12 <= a <= 49, e)
            elif m == 33:
                familii.add("33")
                self.assertTrue(12 <= a <= 33, e)
            else:
                self.assertEqual(m, 11, e)
                familii.add("11 mare")
                self.assertTrue((101 <= a <= 999 and _transport(a)) or 1001 <= a <= 9999, e)
            self._verifica(e, a, m)
        self.assertEqual(familii, {"111", "22", "33", "11 mare"})


if __name__ == "__main__":
    unittest.main()
