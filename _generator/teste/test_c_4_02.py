"""Teste pentru 4.02 - Înmulțirea și împărțirea cu numere cu bară. Rulare: ``python -X utf8 -m unittest test_c_4_02 -q``."""
import re
import unittest

from generator import genereaza

BARA = "̄"


def _cifre(text):
    return [-int(t[:-1]) if t.endswith(BARA) else int(t) for t in text.split()]


def _valoare(cifre):
    v = 0
    for c in cifre:
        v = v * 10 + c
    return v


class Test_4_02(unittest.TestCase):
    """Înmulțirea și împărțirea cu numere cu bară."""

    def _mic(self, e, hi_a, hi_b, hi_c):
        m = re.fullmatch(r"\((.+)\) × (\d)", e["enunt"])
        x, c = _cifre(m.group(1)), int(m.group(2))
        a, b = x[0], -x[1]
        self.assertTrue(2 <= a <= hi_a and 1 <= b <= hi_b and 2 <= c <= hi_c and b * c <= 9, e)
        produs, forma = re.fullmatch(r"(\d+) \((.+)\)", e["raspuns"]).groups()
        self.assertEqual(int(produs), (10 * a - b) * c, e)
        self.assertEqual(_cifre(forma), [a * c, -b * c], e)

    def test_usor_si_oral(self):
        for e in genereaza("4.02", "usor", 30, seed=3):
            self._mic(e, 9, 4, 5)
        for e in genereaza("4.02", "oral", 15, seed=3):
            self._mic(e, 5, 3, 3)

    def test_mediu_cele_doua_familii(self):
        familii = set()
        for e in genereaza("4.02", "mediu", 30, seed=3):
            m = re.fullmatch(r"(\d+) × (\d+), cu (\d+) scris (.+)", e["enunt"])
            if m:
                familii.add("doi_factori")
                x, y = int(m.group(1)), int(m.group(2))
                self.assertTrue(x % 10 in (8, 9) and 18 <= x <= 89, e)
                self.assertTrue(all(1 <= int(ch) <= 5 for ch in str(y)) and y != 11, e)
                self.assertEqual(_valoare(_cifre(m.group(4))), x, e)
                self.assertEqual(int(e["raspuns"]), x * y, e)
            else:
                familii.add("rescrie")
                x, c = map(int, re.fullmatch(r"Rescrie cu bară și înmulțește: (\d+) × (\d)", e["enunt"]).groups())
                self.assertTrue(x % 10 >= 7 and 3 <= c <= 9 and (10 - x % 10) * c <= 9, e)
                produs, forma = re.fullmatch(r"(\d+) \((.+)\)", e["raspuns"]).groups()
                self.assertEqual(int(produs), x * c, e)
                self.assertEqual(_valoare(_cifre(forma)), x * c, e)
        self.assertEqual(familii, {"doi_factori", "rescrie"})

    def test_greu_cele_doua_familii(self):
        familii = set()
        for e in genereaza("4.02", "greu", 30, seed=3):
            m = re.fullmatch(r"(\d+) × (\d+), cu (.+) și (.+)", e["enunt"])
            if m:
                familii.add("inmultire")
                x, y = int(m.group(1)), int(m.group(2))
                self.assertTrue(x % 10 >= 7 and y % 10 >= 7 and x <= 89 and y <= 89, e)
                self.assertFalse(x // 10 + y // 10 == 10 and x % 10 == y % 10, e)
                self.assertEqual((_valoare(_cifre(m.group(3))), _valoare(_cifre(m.group(4)))), (x, y), e)
                self.assertEqual(int(e["raspuns"]), x * y, e)
            else:
                familii.add("impartire")
                n, d = map(int, re.search(r"(\d+) ÷ (\d+)$", e["enunt"]).groups())
                q, r = map(int, re.fullmatch(r"(\d+) rest (\d+)", e["raspuns"]).groups())
                self.assertTrue(100 <= n <= 999 and 27 <= d <= 89 and d % 10 >= 7, e)
                self.assertEqual((q, r), divmod(n, d), e)
                self.assertGreaterEqual(q, 10, e)
        self.assertEqual(familii, {"inmultire", "impartire"})


if __name__ == "__main__":
    unittest.main()
