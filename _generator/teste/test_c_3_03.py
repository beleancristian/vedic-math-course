"""Teste pentru 3.03 - Împărțirea la 9. Rulare: ``python -X utf8 -m unittest test_c_3_03 -q``."""
import re
import unittest

from generator import genereaza


def _date(e):
    """(deîmpărțit, divizor) din enunț și (cât, rest) din răspuns."""
    n, d = (int(x) for x in re.fullmatch(r"Câtul și restul: (\d+) ÷ (\d+)", e["enunt"]).groups())
    q, r = (int(x) for x in re.fullmatch(r"(\d+) rest (\d+)", e["raspuns"]).groups())
    return n, d, q, r


def _sume(n):
    s, out = 0, []
    for c in str(n):
        s += int(c)
        out.append(s)
    return out


class Test_3_03(unittest.TestCase):
    """Împărțirea la 9: sume parțiale, transport, corectarea restului."""

    def _verifica(self, nivel, cate):
        out = []
        for e in genereaza("3.03", nivel, cate, seed=3):
            n, d, q, r = _date(e)
            self.assertEqual(d, 9, e)
            self.assertEqual((q, r), divmod(n, 9), e)
            out.append(n)
        return out

    def test_usor_doua_cifre_fara_corectare(self):
        for n in self._verifica("usor", 30):
            self.assertTrue(10 <= n <= 99 and _sume(n)[-1] <= 8, n)
            self.assertEqual(divmod(n, 9), (n // 10, _sume(n)[-1]), n)

    def test_mediu_sume_partiale_mici(self):
        lungimi = set()
        for n in self._verifica("mediu", 30):
            lungimi.add(len(str(n)))
            self.assertLessEqual(_sume(n)[-1], 8, n)
            self.assertLessEqual(str(n).count("0"), 1, n)
            # câtul se citește direct din sumele parțiale, restul e suma cifrelor
            self.assertEqual(n // 9, int("".join(map(str, _sume(n)[:-1]))), n)
            self.assertEqual(n % 9, _sume(n)[-1], n)
        self.assertEqual(lungimi, {3, 4})

    def test_greu_cele_doua_familii(self):
        familii = set()
        for n in self._verifica("greu", 30):
            s = _sume(n)
            self.assertTrue(1000 <= n <= 9999, n)
            if max(s[:-1]) >= 10:
                familii.add("transport")
                self.assertLessEqual(s[-1], 26, n)
            else:
                familii.add("restul trece")
                self.assertGreaterEqual(s[-1], 9, n)
        self.assertEqual(familii, {"transport", "restul trece"})

    def test_oral_doua_cifre(self):
        for n in self._verifica("oral", 15):
            self.assertTrue(10 <= n <= 89, n)


if __name__ == "__main__":
    unittest.main()
