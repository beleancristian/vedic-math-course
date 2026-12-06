"""Teste pentru 1.09 (înmulțirea și împărțirea cu 10, 100, 1000). Rulare: ``python -X utf8 -m unittest test_c_1_09 -q``."""
import re
import unittest
from fractions import Fraction

from generator import genereaza


def _operatie(e):
    m = re.fullmatch(r"(\d+(?:,\d+)?) ([×÷]) (\d+)", e["enunt"])
    return Fraction(m.group(1).replace(",", ".")), m.group(1), m.group(2), int(m.group(3))


def _scris_exact(raspuns, valoare):
    """Răspunsul e exact valoarea, cu virgulă și fără zerouri inutile după virgulă."""
    if "," in raspuns:
        return not raspuns.endswith("0") and Fraction(raspuns.replace(",", ".")) == valoare
    return raspuns.isdigit() and Fraction(int(raspuns)) == valoare


class Test_1_09(unittest.TestCase):
    """Mutarea pe tije."""

    def test_usor_inmultire_cu_cele_trei_puteri(self):
        puteri = set()
        for e in genereaza("1.09", "usor", 30, seed=3):
            a, _, op, p = _operatie(e)
            puteri.add(p)
            self.assertTrue(op == "×" and 2 <= a <= 99 and a.denominator == 1, e)
            self.assertEqual(e["raspuns"], str(int(a) * p), e)
        self.assertEqual(puteri, {10, 100, 1000})

    def test_mediu_impartire_exacta_si_zerouri_care_raman(self):
        puteri, cu_zero_ramas = set(), 0
        for e in genereaza("1.09", "mediu", 30, seed=3):
            n, _, op, p = _operatie(e)
            puteri.add(p)
            self.assertTrue(op == "÷" and n.denominator == 1 and n % p == 0 and 2 <= n / p <= 999, e)
            self.assertEqual(e["raspuns"], str(int(n / p)), e)
            cu_zero_ramas += int(n / p) % 10 == 0
        self.assertEqual(puteri, {10, 100, 1000})
        self.assertGreaterEqual(cu_zero_ramas, 5)

    def test_greu_zecimale_exacte_cu_virgula(self):
        familii = set()
        for e in genereaza("1.09", "greu", 30, seed=3):
            x, scris, op, p = _operatie(e)
            self.assertIn(p, (10, 100, 1000), e)
            valoare = x * p if op == "×" else x / p
            self.assertTrue(_scris_exact(e["raspuns"], valoare), e)
            if op == "×":
                familii.add("zecimal ×")
                self.assertTrue("," in scris and not scris.endswith("0") and len(scris.split(",")[1]) <= 2, e)
            elif "," in scris:
                familii.add("zecimal ÷")
                self.assertTrue(p in (10, 100) and len(scris.split(",")[1]) == 1 and not scris.endswith("0"), e)
            else:
                familii.add("întreg ÷")
                self.assertTrue(1 <= x <= 9999 and x % p != 0, e)
                self.assertIn(",", e["raspuns"], e)
        self.assertEqual(familii, {"zecimal ×", "zecimal ÷", "întreg ÷"})

    def test_oral_ori_10_ori_100_si_impartit_la_10(self):
        tipuri = set()
        for e in genereaza("1.09", "oral", 15, seed=3):
            x, _, op, p = _operatie(e)
            tipuri.add(op + str(p))
            valoare = x * p if op == "×" else x / p
            self.assertEqual(e["raspuns"], str(int(valoare)), e)
            self.assertTrue(2 <= (x if op == "×" else x / p) <= 99, e)
        self.assertEqual(tipuri, {"×10", "×100", "÷10"})


if __name__ == "__main__":
    unittest.main()
