"""Teste pentru 5.01 - Ecuații într-un pas, doi pași, trei pași. Rulare: ``python -X utf8 -m unittest test_c_5_01 -q``."""
import re
import unittest

from aritmetica import evalueaza
from generator import genereaza


def _inlocuieste(expresie, x):
    """Partea stângă a ecuației, cu x înlocuit: 3x + 5 -> 3*(5) + 5; 2(3x + 4) -> 2*(3*(5) + 4)."""
    e = re.sub(r"(\d)x", r"\1*X", expresie)
    e = re.sub(r"(\d)\(", r"\1*(", e)
    return e.replace("x", "X").replace("X", f"({x})")


def _desfa(e):
    """(partea stângă, partea dreaptă ca întreg, x din răspuns)."""
    stanga, dreapta = e["enunt"].split(" = ")
    m = re.fullmatch(r"x = (\d+)", e["raspuns"])
    return stanga, int(dreapta), int(m.group(1)) if m else None


class Test_5_01(unittest.TestCase):
    """Transpune și aplică: răspunsul se verifică înlocuind x în ecuație."""

    def _verifica_solutia(self, e):
        stanga, dreapta, x = _desfa(e)
        self.assertIsNotNone(x, e)
        self.assertGreater(x, 0, e)
        self.assertGreater(dreapta, 0, e)
        self.assertEqual(stanga.count("x"), 1, e)
        valoare = evalueaza(_inlocuieste(stanga, x))
        self.assertIsNotNone(valoare, e)
        self.assertAlmostEqual(valoare, dreapta, places=9, msg=e)
        return stanga, dreapta, x

    def test_solutia_verifica_ecuatia_la_toate_nivelurile(self):
        for nivel in ("usor", "mediu", "greu", "oral"):
            for e in genereaza("5.01", nivel, 15 if nivel == "oral" else 30, seed=2):
                self._verifica_solutia(e)

    def test_usor_un_pas_patru_familii(self):
        familii = set()
        for e in genereaza("5.01", "usor", 40, seed=3):
            stanga, dreapta, x = self._verifica_solutia(e)
            if m := re.fullmatch(r"x \+ (\d+)", stanga):
                familii.add("+")
                self.assertTrue(12 <= int(m.group(1)) <= 89 and 12 <= x <= 89, e)
            elif m := re.fullmatch(r"x − (\d+)", stanga):
                familii.add("−")
                self.assertTrue(12 <= int(m.group(1)) <= 89 and 5 <= dreapta <= 89, e)
            elif m := re.fullmatch(r"(\d+)x", stanga):
                familii.add("×")
                self.assertTrue(2 <= int(m.group(1)) <= 9 and 3 <= x <= 12, e)
            else:
                m = re.fullmatch(r"x ÷ (\d+)", stanga)
                self.assertIsNotNone(m, e)
                familii.add("÷")
                self.assertTrue(2 <= int(m.group(1)) <= 9 and 3 <= dreapta <= 12, e)
        self.assertEqual(familii, {"+", "−", "×", "÷"})

    def test_mediu_doi_pasi(self):
        familii = set()
        for e in genereaza("5.01", "mediu", 40, seed=3):
            stanga, dreapta, x = self._verifica_solutia(e)
            if m := re.fullmatch(r"(\d+)x ([+−]) (\d+)", stanga):
                familii.add("ax" + m.group(2))
                self.assertTrue(2 <= int(m.group(1)) <= 9 and 2 <= x <= 12 and 3 <= int(m.group(3)) <= 30, e)
            else:
                m = re.fullmatch(r"x ÷ (\d+) ([+−]) (\d+)", stanga)
                self.assertIsNotNone(m, e)
                familii.add("x÷" + m.group(2))
                a, b = int(m.group(1)), int(m.group(3))
                self.assertTrue(2 <= a <= 9 and x % a == 0 and 2 <= x // a <= 12, e)
                self.assertTrue(2 <= b <= 20 if m.group(2) == "+" else 1 <= b < x // a, e)
        self.assertEqual(familii, {"ax+", "ax−", "x÷+", "x÷−"})

    def test_greu_trei_pasi(self):
        familii = set()
        for e in genereaza("5.01", "greu", 45, seed=3):
            stanga, dreapta, x = self._verifica_solutia(e)
            if m := re.fullmatch(r"\((\d+)x ([+−]) (\d+)\) ÷ (\d+)", stanga):
                familii.add("împărțit")
                a, b, c = int(m.group(1)), int(m.group(3)), int(m.group(4))
                self.assertTrue(2 <= a <= 9 and 1 <= b <= 20 and 2 <= c <= 9 and 2 <= x <= 12, e)
            elif m := re.fullmatch(r"(\d+)\((\d+)x ([+−]) (\d+)\)", stanga):
                familii.add("paranteză")
                a, b, c = int(m.group(1)), int(m.group(2)), int(m.group(4))
                self.assertTrue(2 <= a <= 9 and 2 <= b <= 9 and 1 <= c <= 15 and 2 <= x <= 12, e)
            else:
                m = re.fullmatch(r"(\d+)x ÷ (\d+) ([+−]) (\d+)", stanga)
                self.assertIsNotNone(m, e)
                familii.add("fracție")
                a, b, c = int(m.group(1)), int(m.group(2)), int(m.group(4))
                self.assertTrue(2 <= a <= 9 and 2 <= b <= 9 and a != b and 1 <= c <= 20, e)
                self.assertTrue(x % b == 0 and 1 <= x // b <= 6, e)
        self.assertEqual(familii, {"împărțit", "paranteză", "fracție"})

    def test_oral_un_pas_cu_numere_mici(self):
        for e in genereaza("5.01", "oral", 15, seed=3):
            stanga, dreapta, x = self._verifica_solutia(e)
            if m := re.fullmatch(r"x \+ (\d+)", stanga):
                self.assertTrue(2 <= int(m.group(1)) <= 20 and 2 <= x <= 30, e)
            else:
                m = re.fullmatch(r"(\d+)x", stanga)
                self.assertIsNotNone(m, e)
                self.assertTrue(2 <= int(m.group(1)) <= 9 and 2 <= x <= 10, e)

    def test_inlocuirea_din_test_e_corecta(self):
        self.assertEqual(evalueaza(_inlocuieste("2(3x + 4)", 5)), 38)
        self.assertEqual(evalueaza(_inlocuieste("(3x + 2) ÷ 4", 10)), 8)
        self.assertEqual(evalueaza(_inlocuieste("3x ÷ 5 + 4", 10)), 10)


if __name__ == "__main__":
    unittest.main()
