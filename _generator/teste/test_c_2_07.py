"""Teste pentru 2.07 (pătratul numerelor terminate în 5). Rulare: ``python -X utf8 -m unittest test_c_2_07 -q``."""
import re
import unittest

from generator import genereaza


def _familie(e):
    """(familia, numărul terminat în 5 sau partea din față) pentru un exercițiu 2.07."""
    t = e["enunt"]
    m = re.fullmatch(r"(\d+)²", t)
    if m:
        return "patrat", int(m.group(1))
    m = re.fullmatch(r"(\d+),5²", t)
    if m:
        return "zecimal", int(m.group(1))
    m = re.fullmatch(r"Ce număr terminat în 5 are pătratul (\d+)\?", t)
    if m:
        return "invers", int(m.group(1))
    m = re.fullmatch(r"Partea din față la (\d+)²", t)
    if m:
        return "fata", int(m.group(1))
    raise AssertionError(f"enunț necunoscut: {t}")


class Test_2_07(unittest.TestCase):
    """Pătratul numerelor terminate în 5."""

    def _verifica(self, e, fam, x, fata_permisa):
        if fam == "patrat":
            self.assertEqual(x % 10, 5, e)
            self.assertEqual(e["raspuns"], str(x * x), e)
            self.assertIn(x // 10, fata_permisa, e)
        elif fam == "invers":
            n = int(e["raspuns"])
            self.assertTrue(n % 10 == 5 and n * n == x, e)
            self.assertIn(n // 10, fata_permisa, e)
        elif fam == "fata":
            a = x // 10
            self.assertEqual(x % 10, 5, e)
            self.assertEqual(int(e["raspuns"].split()[0]), a * (a + 1), e)

    def test_usor_trei_familii_cu_numere_de_doua_cifre(self):
        familii = set()
        for e in genereaza("2.07", "usor", 30, seed=3):
            fam, x = _familie(e)
            familii.add(fam)
            self._verifica(e, fam, x, range(1, 10))
            if fam == "fata":
                self.assertTrue(15 <= x <= 125, e)
        self.assertEqual(familii, {"patrat", "invers", "fata"})

    def test_mediu_trei_cifre_si_numere_terminate_in_50(self):
        familii = set()
        for e in genereaza("2.07", "mediu", 30, seed=3):
            fam, x = _familie(e)
            self.assertIn(fam, ("patrat", "invers"), e)
            if fam == "patrat" and x % 100 == 50:
                familii.add("cincizeci")
                self.assertTrue(50 <= x <= 950, e)
                self.assertEqual(e["raspuns"], str(x * x), e)
                continue
            familii.add(fam)
            self._verifica(e, fam, x, range(10, 21) if fam == "patrat" else range(21, 31))
        self.assertEqual(familii, {"patrat", "invers", "cincizeci"})

    def test_mediu_familiile_pe_rand(self):
        ex = genereaza("2.07", "mediu", 30, seed=5)
        for j, e in enumerate(ex):
            fam, x = _familie(e)
            asteptat = ("patrat", "invers", "patrat")[j % 3]
            self.assertEqual(fam, asteptat, e)
            if j % 3 == 2:
                self.assertEqual(x % 100, 50, e)
            elif j % 3 == 0:
                self.assertNotEqual(x % 100, 50, e)

    def test_greu_doua_treimi_trei_cifre_o_treime_cu_virgula(self):
        zecimale = 0
        for e in genereaza("2.07", "greu", 30, seed=3):
            fam, x = _familie(e)
            if fam == "zecimal":
                zecimale += 1
                self.assertTrue(1 <= x <= 19, e)
                valoare = (x + 0.5) ** 2
                self.assertAlmostEqual(float(e["raspuns"].replace(",", ".")), valoare, e)
                self.assertTrue(e["raspuns"].endswith(",25"), e)
            else:
                self.assertEqual(fam, "patrat", e)
                self._verifica(e, fam, x, range(20, 100))
        self.assertEqual(zecimale, 10)

    def test_oral_patrate_si_inverse_de_doua_cifre(self):
        familii = set()
        for e in genereaza("2.07", "oral", 15, seed=3):
            fam, x = _familie(e)
            familii.add(fam)
            self._verifica(e, fam, x, range(1, 10))
        self.assertEqual(familii, {"patrat", "invers"})


if __name__ == "__main__":
    unittest.main()
