"""Teste pentru 4.07 (pătratul general prin duplex). Rulare: ``python -X utf8 -m unittest test_c_4_07 -q``."""
import re
import unittest

from generator import genereaza


def _prin_duplexuri(n):
    """Pătratul refăcut din duplexuri, de la stânga: „ce am, ori 10, plus duplexul nou"."""
    c = [int(x) for x in str(n)]
    k = len(c)
    total = 0
    for poz in range(2 * k - 1):
        total = total * 10 + sum(c[j] * c[poz - j] for j in range(k) if 0 <= poz - j < k)
    return total


class Test_4_07(unittest.TestCase):
    """Pătratul general prin duplex."""

    def _patrat(self, e):
        n = int(re.fullmatch(r"(\d+)²", e["enunt"]).group(1))
        self.assertEqual(e["raspuns"], str(n * n), e)
        self.assertEqual(_prin_duplexuri(n), n * n, e)
        self.assertNotIn(n % 10, (0, 5), e)
        self.assertFalse(91 <= n <= 99, e)
        return n

    def test_usor_ultima_cifra_1_4(self):
        for e in genereaza("4.07", "usor", 30, seed=3):
            n = self._patrat(e)
            self.assertTrue(11 <= n <= 84 and 1 <= n % 10 <= 4, e)

    def test_mediu_ultima_cifra_6_9(self):
        for e in genereaza("4.07", "mediu", 30, seed=3):
            n = self._patrat(e)
            self.assertTrue(16 <= n <= 89 and 6 <= n % 10 <= 9, e)

    def test_greu_trei_cifre(self):
        for e in genereaza("4.07", "greu", 30, seed=3):
            n = self._patrat(e)
            a, b, c = (int(x) for x in str(n))
            self.assertTrue(1 <= a <= 3 and 1 <= b <= 6 and c in (1, 2, 3, 4, 6), e)
            self.assertFalse(a == 1 and b == 1, e)

    def test_oral_duplex_si_patrate_mici(self):
        familii = set()
        for e in genereaza("4.07", "oral", 15, seed=3):
            m = re.fullmatch(r"Duplexul lui (\d)(\d)", e["enunt"])
            if m:
                familii.add("duplex")
                a, b = int(m.group(1)), int(m.group(2))
                self.assertLessEqual(a, b, e)
                self.assertEqual(e["raspuns"], str(2 * a * b), e)
            else:
                familii.add("patrat")
                n = self._patrat(e)
                self.assertTrue(1 <= n // 10 <= 6 and 1 <= n % 10 <= 3, e)
        self.assertEqual(familii, {"duplex", "patrat"})


if __name__ == "__main__":
    unittest.main()
