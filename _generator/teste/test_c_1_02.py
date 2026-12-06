"""Teste pentru 1.02 (diferența până la zece și multiplii lui zece). Rulare: ``python -X utf8 -m unittest test_c_1_02 -q``."""
import re
import unittest

from generator import genereaza


def _numere(text):
    return [int(x) for x in re.findall(r"\d+", text)]


class Test_1_02(unittest.TestCase):
    """Prin deficiență."""

    def _verifica_sub(self, e, pas, lo, hi):
        a = _numere(e["enunt"])[0]
        self.assertTrue(lo <= a <= hi and a % 10, e)
        sus = (a // pas + 1) * pas
        self.assertEqual(e["raspuns"], f"{sus - a} ({a} e cu {sus - a} sub {sus})", e)

    def _verifica_aproape(self, e, pas, lo, hi):
        a = _numere(e["enunt"])[0]
        self.assertTrue(lo <= a <= hi and a % 10 and a % pas != pas // 2, e)
        jos, sus = a // pas * pas, (a // pas + 1) * pas
        r = jos if a - jos < sus - a else sus
        self.assertEqual(_numere(e["raspuns"])[0], r, e)
        self.assertEqual(abs(r - a), min(a - jos, sus - a), e)
        self.assertIn(f"cu {abs(r - a)} {'peste' if r < a else 'sub'} {r}", e["raspuns"], e)

    def _verifica_adunare(self, e, pas):
        a, b = _numere(e["enunt"])
        d = pas - a % pas
        self.assertTrue(b % 10 and 12 <= b <= 89 and b > d, e)
        if pas == 10:
            self.assertTrue(17 <= a <= 89 and a % 10 >= 7 and a % 10 + b % 10 >= 10, e)
        else:
            self.assertTrue(191 <= a <= 899 and a % 100 >= 91, e)
        self.assertEqual(_numere(e["raspuns"])[0], a + b, e)

    def test_usor_sub_zecea_urmatoare_si_peste_cea_dinainte(self):
        familii = set()
        for e in genereaza("1.02", "usor", 30, seed=3):
            a = _numere(e["enunt"])[0]
            if "lipsește" in e["enunt"]:
                familii.add("sub")
                self._verifica_sub(e, 10, 11, 99)
            else:
                familii.add("peste")
                self.assertTrue(11 <= a <= 99 and a % 10, e)
                self.assertEqual(e["raspuns"], f"{a % 10} ({a} e cu {a % 10} peste {a // 10 * 10})", e)
        self.assertEqual(familii, {"sub", "peste"})

    def test_mediu_suta_vecina_si_adunarea_cu_zecea(self):
        familii = set()
        for e in genereaza("1.02", "mediu", 30, seed=3):
            if "lipsește" in e["enunt"]:
                familii.add("sub")
                self._verifica_sub(e, 100, 101, 999)
            elif "aproape" in e["enunt"]:
                familii.add("aproape")
                self._verifica_aproape(e, 100, 101, 999)
            else:
                familii.add("adunare")
                self.assertIn("zecea", e["enunt"])
                self._verifica_adunare(e, 10)
        self.assertEqual(familii, {"sub", "aproape", "adunare"})

    def test_greu_mia_vecina_si_adunarea_cu_suta(self):
        familii = set()
        for e in genereaza("1.02", "greu", 30, seed=3):
            if "lipsește" in e["enunt"]:
                familii.add("sub")
                self._verifica_sub(e, 1000, 1001, 9999)
            elif "aproape" in e["enunt"]:
                familii.add("aproape")
                self._verifica_aproape(e, 1000, 1001, 9999)
            else:
                familii.add("adunare")
                self.assertIn("suta", e["enunt"])
                self._verifica_adunare(e, 100)
        self.assertEqual(familii, {"sub", "aproape", "adunare"})

    def test_oral_cea_mai_apropiata_zece_fara_mijloc(self):
        for e in genereaza("1.02", "oral", 15, seed=3):
            self._verifica_aproape(e, 10, 11, 99)
            self.assertNotEqual(_numere(e["enunt"])[0] % 10, 5, e)


if __name__ == "__main__":
    unittest.main()
