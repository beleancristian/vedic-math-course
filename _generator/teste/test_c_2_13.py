"""Teste pentru 2.13 (șabloanele tablelor pe cerc și pătratul vedic). Rulare: ``python -X utf8 -m unittest test_c_2_13 -q``."""
import re
import unittest

from generator import genereaza


def _suma(n):
    """Suma cifrelor redusă, calculată chiar din cifre (nu cu restul la 9), ca verificare independentă."""
    while n > 9:
        n = sum(int(c) for c in str(n))
    return n


def _sir_din_raspuns(r):
    return [int(x) for x in r.split("(")[0].replace(",", " ").split()]


PATRAT = [[_suma(r * c) for c in range(1, 10)] for r in range(1, 10)]


class Test_2_13(unittest.TestCase):

    def _punct(self, e, ks, n_lo, n_hi):
        m = re.fullmatch(r"Pe ce punct al cercului cade (\d+) × (\d+)\?", e["enunt"])
        self.assertIsNotNone(m, e)
        k, n = map(int, m.groups())
        self.assertIn(k, ks, e)
        self.assertTrue(n_lo <= n <= n_hi, e)
        self.assertEqual(e["raspuns"], f"{_suma(k * n)} ({k * n})", e)
        return k, n

    def _sir(self, e, ks):
        m = re.match(r"Tabla lui (\d+) pe cerc(?:, de la \d+ × (\d+) la \d+ × (\d+))?", e["enunt"])
        self.assertIsNotNone(m, e)
        k = int(m.group(1))
        start = int(m.group(2)) if m.group(2) else 1
        if m.group(3):
            self.assertEqual(int(m.group(3)), start + 8, e)
        self.assertIn(k, ks, e)
        self.assertEqual(_sir_din_raspuns(e["raspuns"]), [_suma(k * n) for n in range(start, start + 9)], e)
        if start != 1:
            self.assertNotEqual(_sir_din_raspuns(e["raspuns"]), PATRAT[k - 1], e)
        return k

    def test_usor_tablele_lui_2_si_3(self):
        familii = set()
        for e in genereaza("2.13", "usor", 30, seed=3):
            if e["enunt"].startswith("Pe ce punct"):
                familii.add("punct")
                self._punct(e, (2, 3), 11, 49)
            else:
                familii.add("sir")
                self._sir(e, (2, 3))
        self.assertEqual(familii, {"punct", "sir"})

    def test_mediu_tablele_lui_4_pana_la_8(self):
        familii = set()
        for e in genereaza("2.13", "mediu", 30, seed=3):
            if e["enunt"].startswith("Pe ce punct"):
                familii.add("punct")
                self._punct(e, range(4, 9), 11, 49)
            else:
                familii.add("sir")
                self._sir(e, range(4, 9))
        self.assertEqual(familii, {"punct", "sir"})

    def test_greu_patratul_vedic(self):
        familii = set()
        for e in genereaza("2.13", "greu", 30, seed=3):
            t = e["enunt"]
            m = re.fullmatch(r"(Rândul|Coloana) (\d) din pătratul vedic", t)
            if m:
                familii.add("linie")
                k = int(m.group(2))
                linie = PATRAT[k - 1] if m.group(1) == "Rândul" else [PATRAT[r][k - 1] for r in range(9)]
                self.assertEqual(_sir_din_raspuns(e["raspuns"]), linie, e)
                continue
            if t.startswith("Diagonala"):
                familii.add("linie")
                self.assertEqual(_sir_din_raspuns(e["raspuns"]), [PATRAT[j][j] for j in range(9)], e)
                continue
            if t.startswith("Cealaltă diagonală"):
                familii.add("linie")
                self.assertEqual(_sir_din_raspuns(e["raspuns"]), [PATRAT[j][8 - j] for j in range(9)], e)
                continue
            m = re.fullmatch(r"Pe rândul (\d) al pătratului vedic, în ce coloană e cifra (\d)\?", t)
            if m:
                familii.add("coloana")
                k, d = map(int, m.groups())
                coloane = [c + 1 for c in range(9) if PATRAT[k - 1][c] == d]
                self.assertEqual(len(coloane), 1, e)
                self.assertNotEqual(k, 1, e)
                self.assertTrue(e["raspuns"].startswith(f"{coloane[0]} ("), e)
                continue
            familii.add("doua_cifre")
            k = self._sir(e, range(11, 45))
            self.assertTrue(k % 10 and k % 9, e)
            self.assertIn(f"ca tabla lui {_suma(k)}", e["raspuns"], e)
        self.assertEqual(familii, {"linie", "coloana", "doua_cifre"})

    def test_oral_fapte_din_tabla(self):
        for e in genereaza("2.13", "oral", 15, seed=3):
            k, n = self._punct(e, range(2, 10), 2, 9)
            self.assertLessEqual(k, n, e)
            self.assertGreaterEqual(k * n, 10, e)

    def test_perechile_care_fac_9_dau_acelasi_desen_oglindit(self):
        for k in range(1, 9):
            # căsuță cu căsuță fac 9, sau sunt amândouă 9 (acolo unde produsul se împarte la 9)
            self.assertTrue(all(PATRAT[k - 1][c] + PATRAT[8 - k][c] == 9 or PATRAT[k - 1][c] == PATRAT[8 - k][c] == 9
                                for c in range(9)), k)


if __name__ == "__main__":
    unittest.main()
