"""Teste pentru 3.08 (regulile de divizibilitate). Rulare: ``python -X utf8 -m unittest test_c_3_08 -q``."""
import re
import unittest

from generator import genereaza


def _radacina(n):
    return 9 if n % 9 == 0 else n % 9


def _intrebare(e):
    m = re.fullmatch(r"Se împarte (\d+) la (\d+)\?", e["enunt"])
    return int(m.group(1)), int(m.group(2))


class Test_3_08(unittest.TestCase):
    """Regulile de divizibilitate."""

    def _da_nu(self, nivel, divizori, n):
        exercitii = genereaza("3.08", nivel, n, seed=3)
        vazuti = set()
        for e in exercitii:
            a, d = _intrebare(e)
            vazuti.add(d)
            self.assertIn(d, divizori, e)
            self.assertTrue(e["raspuns"].startswith("da (" if a % d == 0 else "nu ("), e)
            if d in (3, 9):
                self.assertIn(f"suma cifrelor dă {_radacina(a)})", e["raspuns"], e)
            if d in (2, 5, 10):
                self.assertIn(f"ultima cifră e {a % 10})", e["raspuns"], e)
        return exercitii, vazuti

    def test_usor_divizorii_2_5_10_3_9_cinci_da_cinci_nu(self):
        ex, vazuti = self._da_nu("usor", {2, 5, 10, 3, 9}, 30)
        self.assertEqual(vazuti, {2, 5, 10, 3, 9})
        for bloc in (ex[:10], ex[10:20], ex[20:]):
            self.assertEqual(sum(e["raspuns"].startswith("da") for e in bloc), 5)
        for e in ex:
            self.assertTrue(100 <= _intrebare(e)[0] <= 9999, e)

    def test_mediu_divizorii_4_8_11_6_12_si_capcanele(self):
        ex, vazuti = self._da_nu("mediu", {4, 8, 11, 6, 12}, 60)
        self.assertEqual(vazuti, {4, 8, 11, 6, 12})
        self.assertEqual(sum(e["raspuns"].startswith("da") for e in ex[:10]), 5)
        for e in ex:
            a, d = _intrebare(e)
            if d == 4 and a % 4:
                self.assertEqual(a % 2, 0, e)  # „nu" la 4 e mereu un număr par
            if d == 8 and a % 8:
                self.assertEqual(a % 4, 0, e)  # „nu" la 8 se împarte totuși la 4
            if d == 11:
                alt = sum(int(c) * (1 if j % 2 == 0 else -1) for j, c in enumerate(reversed(str(a))))
                self.assertIn(f"suma alternantă {alt}".replace("-", "−"), e["raspuns"], e)
            if d in (6, 12) and a % d:
                self.assertTrue(a % 2 == 0 or a % 3 == 0, e)  # trece măcar o condiție

    def test_greu_resturi_si_cifra_lipsa(self):
        familii = set()
        for e in genereaza("3.08", "greu", 30, seed=3):
            m = re.fullmatch(r"Restul împărțirii lui (\d+) la (9|11), fără să împarți", e["enunt"])
            if m:
                a, d = int(m.group(1)), int(m.group(2))
                familii.add(d)
                self.assertEqual(int(e["raspuns"]), a % d, e)
                continue
            familii.add("lipsa")
            scris = re.search(r"[\d_]{4,}", e["enunt"]).group(0)
            self.assertEqual(scris.count("_"), 1, e)
            self.assertFalse(scris.startswith("_"), e)
            self.assertIn(len(scris), (4, 5), e)
            potrivite = [c for c in range(10) if int(scris.replace("_", str(c))) % 11 == 0]
            self.assertEqual(potrivite, [int(e["raspuns"])], e)
        self.assertEqual(familii, {9, 11, "lipsa"})

    def test_oral_la_3_si_9(self):
        ex, vazuti = self._da_nu("oral", {3, 9}, 15)
        self.assertEqual(vazuti, {3, 9})
        for e in ex:
            self.assertTrue(12 <= _intrebare(e)[0] <= 999, e)

    def test_restul_la_11_prinde_cifrele_vecine_inversate(self):
        """Ce spune fișa: două cifre vecine diferite, inversate, schimbă mereu restul la 11 (nu și suma cifrelor)."""
        for n in (1216, 7832, 9118, 40387, 123456):
            s = str(n)
            for j in range(len(s) - 1):
                if s[j] != s[j + 1]:
                    m = int(s[:j] + s[j + 1] + s[j] + s[j + 2:])
                    self.assertNotEqual(m % 11, n % 11, (n, m))
                    self.assertEqual(m % 9, n % 9, (n, m))


if __name__ == "__main__":
    unittest.main()
