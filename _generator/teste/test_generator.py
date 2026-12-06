"""Teste pentru generatorul de exerciții. Rulare: ``python -X utf8 -m unittest discover -q`` din acest folder."""
import re
import unittest

from aritmetica import evalueaza
from generator import GENERATOARE, NIVELURI, genereaza


def _numar_din_raspuns(raspuns):
    """Primul număr din răspuns ("57 lei" -> 57.0)."""
    m = re.search(r"-?\d+(?:[.,]\d+)?", raspuns)
    return float(m.group(0).replace(",", ".")) if m else None


class TestGeneral(unittest.TestCase):
    """Se aplică automat oricărui concept înregistrat."""

    def test_da_exercitii_distincte_la_toate_nivelurile(self):
        for cod in GENERATOARE:
            for nivel in NIVELURI:
                n = 5 if nivel == "oral" else 10
                ex = genereaza(cod, nivel, n, seed=1)
                self.assertEqual(len(ex), n, (cod, nivel))
                self.assertEqual(len({e["enunt"] for e in ex}), n, (cod, nivel))
                for e in ex:
                    self.assertTrue(e["enunt"].strip(), (cod, nivel))
                    self.assertTrue(e["raspuns"].strip(), (cod, nivel))

    def test_raspunsurile_numerice_sunt_corecte(self):
        """Și rezerva: 30 de exerciții distincte pe nivel scris, 15 la orale (de trei ori blocul)."""
        for cod in GENERATOARE:
            for nivel in NIVELURI:
                for e in genereaza(cod, nivel, 15 if nivel == "oral" else 30, seed=2):
                    v = evalueaza(e["enunt"])
                    if v is None:
                        continue
                    r = _numar_din_raspuns(e["raspuns"])
                    self.assertIsNotNone(r, (cod, nivel, e))
                    self.assertAlmostEqual(v, r, places=6, msg=(cod, nivel, e))

    def test_acelasi_seed_da_aceleasi_exercitii(self):
        for cod in GENERATOARE:
            self.assertEqual(genereaza(cod, "mediu", 10, seed=7), genereaza(cod, "mediu", 10, seed=7))
            self.assertNotEqual(genereaza(cod, "mediu", 10, seed=7), genereaza(cod, "mediu", 10, seed=8))


class TestAritmetica(unittest.TestCase):
    def test_notatia_din_fise(self):
        self.assertEqual(evalueaza("38 + 10 − 3"), 45)
        self.assertEqual(evalueaza("97 × 94"), 9118)
        self.assertEqual(evalueaza("470 ÷ 10"), 47)
        self.assertEqual(evalueaza("35²"), 1225)
        self.assertEqual(evalueaza("√5329"), 73)
        self.assertAlmostEqual(evalueaza("4 × 0,25"), 1)
        self.assertEqual(evalueaza("(97 − 6)"), 91)

    def test_textul_nu_se_evalueaza(self):
        self.assertIsNone(evalueaza("Plătești 43 lei"))
        self.assertIsNone(evalueaza("abs(3)"))
        self.assertIsNone(evalueaza("__import__('os')"))
        self.assertIsNone(evalueaza(""))
        self.assertIsNone(evalueaza("3 × 6)"))


class Test_1_04(unittest.TestCase):
    """Toate din 9 și ultimul din 10."""

    @staticmethod
    def _numere(e):
        return [int(x) for x in re.findall(r"\d+", e["enunt"])]

    def test_usor_scade_din_100_fara_zeci_rotunde(self):
        cu_bani = 0
        for e in genereaza("1.04", "usor", 60, seed=3):
            nums = self._numere(e)
            self.assertIn(100, nums, e)
            a = [x for x in nums if x != 100][0]
            self.assertTrue(11 <= a <= 99 and a % 10 != 0, e)
            self.assertEqual(_numar_din_raspuns(e["raspuns"]), 100 - a, e)
            cu_bani += "lei" in e["enunt"]
        self.assertGreater(cu_bani, 5)

    def test_mediu_scade_din_1000_trei_cifre_fara_zero_final(self):
        for e in genereaza("1.04", "mediu", 60, seed=3):
            m, a = self._numere(e)
            self.assertEqual(m, 1000, e)
            self.assertTrue(101 <= a <= 999 and a % 10 != 0, e)

    def test_greu_acopera_cele_trei_familii(self):
        familii = set()
        for e in genereaza("1.04", "greu", 40, seed=3):
            m, a = self._numere(e)
            if m == 10000:
                familii.add("zece_mii")
                self.assertTrue(1001 <= a <= 9999 and a % 10 != 0, e)
            elif m == 1000:
                familii.add("zerouri")
                self.assertTrue(110 <= a <= 990 and a % 10 == 0, e)
            else:
                familii.add("rotund")
                self.assertTrue(2000 <= m <= 9000 and m % 1000 == 0 and 1001 <= a < m and a % 10 != 0, e)
        self.assertEqual(familii, {"zece_mii", "zerouri", "rotund"})

    def test_oral_e_doar_din_100(self):
        for e in genereaza("1.04", "oral", 20, seed=3):
            m, a = self._numere(e)
            self.assertEqual(m, 100)
            self.assertTrue(11 <= a <= 99 and a % 10 != 0, e)


def _numere(e):
    return [int(x) for x in re.findall(r"\d+", e["enunt"])]


def _radacina(n):
    return 9 if n % 9 == 0 else n % 9


class Test_1_01(unittest.TestCase):
    """Cercul celor zece puncte."""

    def test_usor_si_oral_perechi_la_10_sau_100(self):
        for nivel in ("usor", "oral"):
            for e in genereaza("1.01", nivel, 30, seed=3):
                x, tot = _numere(e)
                self.assertIn(tot, (10, 100), e)
                self.assertTrue(1 <= x <= 9 if tot == 10 else x in range(10, 100, 10), e)
                self.assertEqual(int(e["raspuns"]), tot - x, e)

    def test_mediu_pana_la_zecea_urmatoare(self):
        for e in genereaza("1.01", "mediu", 40, seed=3):
            a, z = _numere(e)
            self.assertTrue(11 <= a <= 89 and a % 10 and z == (a // 10 + 1) * 10, e)
            self.assertEqual(int(e["raspuns"]), z - a, e)

    def test_greu_acopera_cele_trei_familii(self):
        familii = set()
        for e in genereaza("1.01", "greu", 30, seed=3):
            nums = _numere(e)
            if "?" in e["enunt"]:
                a, t = nums
                familii.add("suta" if t == 100 else "zeci")
                self.assertTrue(a % 10 and t % 10 == 0, e)
                if t != 100:
                    self.assertTrue(11 <= a <= 69 and t >= (a // 10 + 2) * 10, e)
                self.assertEqual(int(e["raspuns"]), t - a, e)
            else:
                familii.add("perechi")
                self.assertEqual(len(nums), 4, e)
                unitati = sorted(n % 10 for n in nums)
                self.assertTrue(any(unitati[j] + unitati[k] == 10 for j in range(4) for k in range(j + 1, 4)), e)
        self.assertEqual(familii, {"suta", "zeci", "perechi"})


class Test_1_03(unittest.TestCase):
    """Prin adunare și prin scădere."""

    def test_usor_trece_peste_zece(self):
        for e in genereaza("1.03", "usor", 40, seed=3):
            a, b = _numere(e)
            self.assertTrue("+" in e["enunt"] and 6 <= b <= 9 and a % 10 + b >= 10, e)

    def test_mediu_scade_cu_imprumut(self):
        for e in genereaza("1.03", "mediu", 40, seed=3):
            a, b = _numere(e)
            self.assertTrue("−" in e["enunt"] and 6 <= b <= 9 and a % 10 < b, e)

    def test_greu_b_aproape_de_o_zece_si_ambele_operatii(self):
        semne = set()
        for e in genereaza("1.03", "greu", 30, seed=3):
            a, b = _numere(e)
            self.assertTrue(101 <= a <= 999 and b % 10 in (7, 8, 9) and 17 <= b <= 99, e)
            semne.add("+" if "+" in e["enunt"] else "−")
        self.assertEqual(semne, {"+", "−"})

    def test_oral_plus_8_sau_9(self):
        for e in genereaza("1.03", "oral", 30, seed=3):
            a, b = _numere(e)
            self.assertTrue(b in (8, 9) and a % 10 + b >= 10, e)


class Test_1_06(unittest.TestCase):
    """Suma cifrelor."""

    def test_raspunsul_e_suma_redusa(self):
        for nivel, (lo, hi) in (("usor", (100, 999)), ("mediu", (1000, 99999)), ("oral", (10, 999))):
            for e in genereaza("1.06", nivel, 30, seed=3):
                a = _numere(e)[0]
                self.assertTrue(lo <= a <= hi, e)
                self.assertEqual(int(e["raspuns"]), _radacina(a), e)

    def test_mediu_are_ce_elimina(self):
        for e in genereaza("1.06", "mediu", 30, seed=3):
            c = [int(x) for x in str(_numere(e)[0])]
            self.assertTrue(9 in c or any(c[j] + c[k] == 9 for j in range(len(c)) for k in range(j + 1, len(c))), e)

    def test_greu_cifra_lipsa_are_raspuns_unic(self):
        cu_lipsa = 0
        for e in genereaza("1.06", "greu", 30, seed=3):
            if "_" not in e["enunt"]:
                a = _numere(e)[0]
                self.assertTrue(100000 <= a <= 9999999 and int(e["raspuns"]) == _radacina(a), e)
                continue
            cu_lipsa += 1
            scris = re.search(r"[\d_]+_[\d_]*|_[\d]+", e["enunt"]).group(0)
            self.assertFalse(scris.startswith("_"), e)
            potrivite = [d for d in range(10) if sum(int(x) for x in scris.replace("_", str(d))) % 9 == 0]
            self.assertEqual(potrivite, [int(e["raspuns"])], e)
        self.assertGreater(cu_lipsa, 10)


class Test_2_05(unittest.TestCase):
    """Numere apropiate de o bază."""

    def test_usor_si_oral_sub_100(self):
        for nivel, lo in (("usor", 91), ("oral", 94)):
            for e in genereaza("2.05", nivel, 15 if nivel == "oral" else 30, seed=3):
                a, b = _numere(e)
                self.assertTrue(lo <= a <= 99 and lo <= b <= 99, e)

    def test_mediu_cele_trei_familii(self):
        familii = set()
        for e in genereaza("2.05", "mediu", 30, seed=3):
            a, b = _numere(e)
            if a <= 9:
                familii.add("zece")
                self.assertTrue(5 <= b <= 9, e)
            elif a > 100:
                familii.add("peste")
                self.assertTrue(101 <= b <= 109, e)
            else:
                familii.add("transport")
                self.assertTrue(100 <= (100 - a) * (100 - b) <= 144 and 90 not in (a, b), e)
        self.assertEqual(familii, {"zece", "peste", "transport"})

    def test_greu_cele_trei_familii(self):
        familii = set()
        for e in genereaza("2.05", "greu", 30, seed=3):
            a, b = sorted(_numere(e))
            if a < 100 < b and a >= 91:
                familii.add("mixt")
            elif a >= 992:
                familii.add("mie")
                self.assertTrue((a < 1000) == (b < 1000), e)
            else:
                familii.add("proportional")
                baza = 50 if b < 100 else 200
                self.assertTrue((a - baza) * (b - baza) > 0, e)
        self.assertEqual(familii, {"mixt", "mie", "proportional"})


class Test_2_06(unittest.TestCase):
    """Ultimul totalizând zece."""

    def test_usor_mediu_oral_prefix_egal_unitati_zece(self):
        for nivel, (lo, hi) in (("usor", (1, 9)), ("mediu", (10, 20)), ("oral", (1, 5))):
            for e in genereaza("2.06", nivel, 15 if nivel == "oral" else 30, seed=3):
                x, y = _numere(e)
                self.assertTrue(x // 10 == y // 10 and lo <= x // 10 <= hi and x % 10 + y % 10 == 10, e)

    def test_greu_oglinda(self):
        for e in genereaza("2.06", "greu", 30, seed=3):
            x, y = _numere(e)
            self.assertTrue(x % 10 == y % 10 != 0 and x // 10 + y // 10 == 10, e)


class Test_2_09(unittest.TestCase):
    """Vertical și încrucișat."""

    @staticmethod
    def _transporturi(x, y):
        a, b, c, d = x // 10, x % 10, y // 10, y % 10
        return (b * d >= 10) + (a * d + b * c + b * d // 10 >= 10)

    def test_usor_si_oral_fara_transport(self):
        for nivel, hi, n in (("usor", 4, 30), ("oral", 3, 15)):
            for e in genereaza("2.09", nivel, n, seed=3):
                x, y = _numere(e)
                self.assertTrue(max(int(ch) for ch in f"{x}{y}") <= hi and self._transporturi(x, y) == 0, e)
                self.assertNotIn(11, (x, y), e)

    def test_mediu_exact_un_transport(self):
        for e in genereaza("2.09", "mediu", 30, seed=3):
            self.assertEqual(self._transporturi(*_numere(e)), 1, e)
            self.assertNotIn(11, _numere(e), e)

    def test_greu_cifre_mari_fara_cazuri_pentru_alte_metode(self):
        from generator import _2_06_se_potriveste
        for e in genereaza("2.09", "greu", 30, seed=3):
            x, y = _numere(e)
            self.assertTrue(min(int(ch) for ch in f"{x}{y}") >= 4, e)
            self.assertFalse(_2_06_se_potriveste(x, y) or (x >= 91 and y >= 91), e)


class Test_2_12(unittest.TestCase):
    """Verificarea înmulțirii prin suma cifrelor."""

    def test_usor_si_mediu_jumatate_corecte_iar_greselile_se_prind(self):
        for nivel in ("usor", "mediu"):
            corecte = 0
            for e in genereaza("2.12", nivel, 30, seed=3):
                a, b, c = _numere(e)[:3]
                if c == a * b:
                    corecte += 1
                    self.assertTrue(e["raspuns"].startswith("da"), e)
                else:
                    self.assertTrue(e["raspuns"].startswith("nu"), e)
                    self.assertNotEqual(_radacina(c), _radacina(a * b), e)
                    self.assertEqual(len(str(c)), len(str(a * b)), e)
            self.assertEqual(corecte, 15, nivel)

    def test_greu_greselile_scapa_verificarii(self):
        gresite = 0
        for e in genereaza("2.12", "greu", 30, seed=3):
            a, b, c = _numere(e)[:3]
            self.assertEqual(_radacina(c), _radacina(a * b), e)
            if c != a * b:
                gresite += 1
                self.assertEqual(sorted(str(c)), sorted(str(a * b)), e)
                self.assertEqual(e["raspuns"], f"nu, corect e {a * b}", e)
            else:
                self.assertEqual(e["raspuns"], "da", e)
        self.assertEqual(gresite, 15)

    def test_oral_cifra_de_control(self):
        for e in genereaza("2.12", "oral", 30, seed=3):
            a, b = _numere(e)
            self.assertEqual(int(e["raspuns"]), _radacina(a * b), e)


if __name__ == "__main__":
    unittest.main()
