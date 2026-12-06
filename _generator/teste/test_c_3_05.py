"""Teste pentru 3.05 - Divizor sub bază, cât de două cifre. Rulare: ``python -X utf8 -m unittest test_c_3_05 -q``."""
import random
import re
import unittest

from concepte.c_3_05 import coloane
from generator import genereaza


def _date(e):
    n, d = (int(x) for x in re.fullmatch(r"Câtul și restul: (\d+) ÷ (\d+)", e["enunt"]).groups())
    q, r = (int(x) for x in re.fullmatch(r"(\d+) rest (\d+)", e["raspuns"]).groups())
    return n, d, q, r


def _valoare(parti):
    v = 0
    for x in parti:
        v = v * 10 + x
    return v


class Test_3_05(unittest.TestCase):
    """Complementul de două și trei cifre, câtul de două cifre."""

    def test_asezarea_pe_coloane_e_exacta(self):
        """Pentru orice număr: cât brut × divizor + rest brut = deîmpărțit (exemplul din fișă: 1234 ÷ 88)."""
        self.assertEqual(coloane(1234, 88, 2), ([1, 3], [8, 10], [12, 36]))
        rng = random.Random(1)
        for _ in range(2000):
            k = rng.choice((1, 2, 3))
            d = rng.randint(10 ** k - 19 if k > 1 else 7, 10 ** k - 1)
            n = rng.randint(10 ** k, 10 ** (k + 3))
            cat, rest, _ = coloane(n, d, k)
            self.assertEqual(_valoare(cat) * d + _valoare(rest), n, (n, d, k))

    def _toate(self, nivel, cate):
        out = []
        for e in genereaza("3.05", nivel, cate, seed=3):
            if "lipsește" in e["enunt"]:
                out.append(e)
                continue
            n, d, q, r = _date(e)
            self.assertEqual((q, r), divmod(n, d), e)
            out.append((n, d, q, r))
        return out

    def test_usor_fara_transport(self):
        for n, d, q, r in self._toate("usor", 30):
            self.assertTrue(d in (88, 89, 91, 92, 93, 94, 95, 96, 97) and 1000 <= n <= 9999 and 10 <= q <= 99, n)
            cat, rest, produse = coloane(n, d, 2)
            self.assertTrue(max(cat + rest) <= 9 and max(produse) < 100, (n, d))
            self.assertEqual((_valoare(cat), _valoare(rest)), (q, r), (n, d))

    def test_mediu_cu_transport_si_cel_mult_o_corectare(self):
        for n, d, q, r in self._toate("mediu", 30):
            self.assertTrue(d in (88, 89, 91, 92, 93, 94, 95, 96, 97) and 10 <= q <= 99, n)
            cat, rest, produse = coloane(n, d, 2)
            self.assertTrue(max(cat + rest) >= 10 or _valoare(rest) >= d, (n, d))
            self.assertTrue(_valoare(rest) < 2 * d and max(produse) < 100, (n, d))

    def test_greu_divizor_de_trei_cifre(self):
        for n, d, q, r in self._toate("greu", 30):
            self.assertTrue(881 <= d <= 899 and d % 10 and 10000 <= n <= 39999 and 10 <= q <= 99, (n, d))
            cat, rest, _ = coloane(n, d, 3)
            self.assertTrue(cat[1] <= 9 and _valoare(rest) < 2 * d, (n, d))

    def test_oral_complement_si_cat_de_o_cifra(self):
        familii = set()
        for x in self._toate("oral", 15):
            if isinstance(x, dict):
                familii.add("complement")
                d = int(re.search(r"lui (\d+)", x["enunt"]).group(1))
                self.assertTrue(81 <= d <= 98 and d != 90 and int(x["raspuns"]) == 100 - d, x)
            else:
                familii.add("cat")
                n, d, q, r = x
                self.assertTrue(100 <= n <= 399 and q == n // 100 and r == n % 100 + q * (100 - d), x)
        self.assertEqual(familii, {"complement", "cat"})


if __name__ == "__main__":
    unittest.main()
