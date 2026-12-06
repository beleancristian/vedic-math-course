"""Teste pentru 3.04 - Împărțirea la 8, 7 și la 99, 98. Rulare: ``python -X utf8 -m unittest test_c_3_04 -q``."""
import re
import unittest

from generator import genereaza


def _date(e):
    n, d = (int(x) for x in re.fullmatch(r"Câtul și restul: (\d+) ÷ (\d+)", e["enunt"]).groups())
    q, r = (int(x) for x in re.fullmatch(r"(\d+) rest (\d+)", e["raspuns"]).groups())
    return n, d, q, r


class Test_3_04(unittest.TestCase):
    """Complementul 01, 02, 2, 3."""

    def _toate(self, nivel, cate):
        out = []
        for e in genereaza("3.04", nivel, cate, seed=3):
            n, d, q, r = _date(e)
            self.assertEqual((q, r), divmod(n, d), e)
            self.assertTrue(0 <= r < d, e)
            out.append((n, d))
        return out

    def test_usor_la_99_fara_transport(self):
        for n, d in self._toate("usor", 30):
            self.assertEqual(d, 99)
            a, b, c, e = (int(x) for x in str(n))
            self.assertTrue(1000 <= n <= 9999 and a + c <= 9 and b + e <= 9 and (a + c, b + e) != (9, 9), n)
            self.assertEqual(divmod(n, 99), (n // 100, n // 100 + n % 100), n)

    def test_mediu_la_8_doua_si_trei_cifre(self):
        lungimi = set()
        for n, d in self._toate("mediu", 30):
            self.assertEqual(d, 8)
            lungimi.add(len(str(n)))
            if n >= 100:
                a, b, c = (int(x) for x in str(n))
                self.assertTrue(b + 2 * a <= 9 and c + 2 * (b + 2 * a) <= 23, n)
            else:
                self.assertTrue(10 <= n <= 99, n)
        self.assertEqual(lungimi, {2, 3})

    def test_greu_la_98_si_la_7(self):
        divizori = set()
        for n, d in self._toate("greu", 30):
            divizori.add(d)
            if d == 98:
                self.assertTrue(1000 <= n <= 4999 and n % 100 + 2 * (n // 100) < 196, n)
            else:
                self.assertEqual(d, 7)
                a, b, _ = (int(x) for x in str(n))
                self.assertTrue(1 <= a <= 3 and b + 3 * a <= 9, n)
        self.assertEqual(divizori, {98, 7})

    def test_oral_trei_cifre_la_99(self):
        for n, d in self._toate("oral", 15):
            self.assertTrue(d == 99 and 100 <= n <= 999 and n // 100 + n % 100 <= 98, n)


if __name__ == "__main__":
    unittest.main()
