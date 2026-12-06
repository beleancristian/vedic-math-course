"""Teste pentru 5.05 - Ecuații speciale. Rulare: ``python -X utf8 -m unittest test_c_5_05 -q``.

Verificarea e independentă de generator: enunțul se citește ca text, se evaluează cu fracții exacte,
soluția din răspuns se înlocuiește în ambele părți, iar condiția regulii se recitește din numere.
"""
import ast
import re
import unittest
from fractions import Fraction

from generator import genereaza

NUMAR = r"(−?\d+)"


def _int(s):
    return int(s.replace("−", "-"))


def _python(expr):
    """Notația din fișe -> Python: − în -, ³ în **3, 2x în 2*x, )( în )*(, 5( în 5*(."""
    e = expr.replace("−", "-").replace("³", "**3").replace("×", "*")
    e = re.sub(r"(\d)x", r"\1*x", e)
    e = re.sub(r"(\d)\(", r"\1*(", e)
    return e.replace(")(", ")*(")


def valoare(expr, x):
    """Valoarea exactă a expresiei în x (Fraction). Acceptă doar numere, x, + - * / ** și paranteze."""
    def nod(n):
        if isinstance(n, ast.Expression):
            return nod(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, int):
            return Fraction(n.value)
        if isinstance(n, ast.Name) and n.id == "x":
            return Fraction(x)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -nod(n.operand)
        if isinstance(n, ast.BinOp):
            s, d = nod(n.left), nod(n.right)
            if isinstance(n.op, ast.Add):
                return s + d
            if isinstance(n.op, ast.Sub):
                return s - d
            if isinstance(n.op, ast.Mult):
                return s * d
            if isinstance(n.op, ast.Div):
                return s / d
            if isinstance(n.op, ast.Pow):
                return s ** int(d)
        raise ValueError(f"nu înțeleg {ast.dump(n)}")
    return nod(ast.parse(_python(expr), mode="eval"))


def solutie(e):
    return _int(re.match(r"x = " + NUMAR, e["raspuns"]).group(1))


class Test_5_05(unittest.TestCase):
    """Ecuații speciale."""

    def verifica_prin_inlocuire(self, e):
        stanga, dreapta = e["enunt"].split(" = ")
        x = solutie(e)
        self.assertEqual(valoare(stanga, x), valoare(dreapta, x), e)
        # nu e o identitate: există valori (unde se poate împărți) la care părțile diferă
        diferite = 0
        for v in range(x + 1, x + 8):
            try:
                diferite += valoare(stanga, v) != valoare(dreapta, v)
            except ZeroDivisionError:
                pass
        self.assertGreater(diferite, 0, e)

    def test_toate_nivelurile_se_verifica_prin_inlocuire(self):
        for nivel, n in (("usor", 30), ("mediu", 30), ("greu", 30), ("oral", 15)):
            for e in genereaza("5.05", nivel, n, seed=5):
                self.verifica_prin_inlocuire(e)

    def test_usor_si_oral_factor_comun_si_produs(self):
        for nivel, n, hi_p, hi_prod in (("usor", 30, 9, 72), ("oral", 15, 5, 24)):
            familii = set()
            for e in genereaza("5.05", nivel, n, seed=5):
                m = re.fullmatch(r"(\d)\(x ([+−]) (\d+)\) = (\d)\(x ([+−]) (\d+)\)", e["enunt"])
                if m:
                    familii.add("factor")
                    self.assertNotEqual(m.group(1), m.group(4), e)
                    self.assertEqual(m.group(2, 3), m.group(5, 6), e)
                    self.assertTrue(1 <= int(m.group(3)) <= hi_p, e)
                    continue
                p = re.fullmatch(r"\(x \+ (\d+)\)\(x \+ (\d+)\) = \(x \+ (\d+)\)\(x \+ (\d+)\)", e["enunt"])
                self.assertIsNotNone(p, e)
                familii.add("produs")
                a, b, c, d = map(int, p.groups())
                self.assertTrue(a * b == c * d <= hi_prod and a + b != c + d and a != b and c != d, e)
                self.assertEqual(solutie(e), 0, e)
            self.assertEqual(familii, {"factor", "produs"}, nivel)

    def test_mediu_trei_familii_cu_conditia_regulii(self):
        familii = set()
        for e in genereaza("5.05", "mediu", 30, seed=5):
            t = e["enunt"]
            fr = re.fullmatch(r"\((.+)\)/\((.+)\) = \((.+)\)/\((.+)\)", t)
            num = re.fullmatch(r"(\d)/\((.+)\) \+ (\d)/\((.+)\) = 0", t)
            if fr:
                familii.add("sume")
                n1, d1, n2, d2 = fr.groups()
                # suma numărătorilor și suma numitorilor sunt aceeași expresie (egale în orice x)
                for v in (0, 1, 2):
                    self.assertEqual(valoare(n1, v) + valoare(n2, v), valoare(d1, v) + valoare(d2, v), e)
                # numărătorul și numitorul din stânga diferă printr-o constantă nenulă
                dif = {valoare(n1, v) - valoare(d1, v) for v in (0, 1, 2)}
                self.assertEqual(len(dif), 1, e)
                self.assertNotEqual(dif, {0}, e)
                x = solutie(e)
                self.assertEqual(valoare(n1, x) + valoare(n2, x), 0, e)
            elif num:
                familii.add("numarator")
                self.assertEqual(num.group(1), num.group(3), e)
                x = solutie(e)
                self.assertEqual(valoare(num.group(2), x) + valoare(num.group(4), x), 0, e)
            else:
                familii.add("produs")
                p = re.fullmatch(r"\(x ([+−]) (\d+)\)\(x ([+−]) (\d+)\) = \(x ([+−]) (\d+)\)\(x ([+−]) (\d+)\)", t)
                self.assertIsNotNone(p, e)
                g = p.groups()
                a, b, c, d = (int(g[k + 1]) * (-1 if g[k] == "−" else 1) for k in (0, 2, 4, 6))
                self.assertTrue(a * b == c * d and a + b != c + d and min(a, b, c, d) < 0, e)
                self.assertEqual(solutie(e), 0, e)
        self.assertEqual(familii, {"sume", "numarator", "produs"})

    def test_greu_patru_fractii_deghizate_si_cuburi(self):
        familii = set()
        for e in genereaza("5.05", "greu", 30, seed=5):
            t = e["enunt"]
            x = solutie(e)
            if "³" in t:
                familii.add("cuburi")
                c = re.fullmatch(r"\(x ([+−]) (\d+)\)³ \+ \(x ([+−]) (\d+)\)³ = 2\(x ([+−]) (\d+)\)³", t)
                self.assertIsNotNone(c, e)
                g = c.groups()
                a, b, m = (int(g[k + 1]) * (-1 if g[k] == "−" else 1) for k in (0, 2, 4))
                self.assertTrue(a != b and a + b == 2 * m and x == -m, e)
                continue
            f = re.fullmatch(r"1/\(x ([+−]) (\d+)\) ([+−]) 1/\(x ([+−]) (\d+)\) = 1/\(x ([+−]) (\d+)\) ([+−]) 1/\(x ([+−]) (\d+)\)", t)
            self.assertIsNotNone(f, e)
            g = f.groups()
            t1, t2, t3, t4 = (int(g[k + 1]) * (-1 if g[k] == "−" else 1) for k in (0, 3, 5, 8))
            if g[2] == "+":
                familii.add("fractii")
                a, b, c, d = t1, t2, t3, t4
            else:
                familii.add("deghizat")
                self.assertEqual(g[7], "−", e)
                a, c, d, b = t1, t2, t3, t4  # 1/(x+a) − 1/(x+c) = 1/(x+d) − 1/(x+b)
            self.assertTrue(a + b == c + d and a != b and c != d and {a, b} != {c, d}, e)
            self.assertEqual(2 * x + a + b, 0, e)
        self.assertEqual(familii, {"fractii", "deghizat", "cuburi"})

    def test_contraexemplul_din_fisa_nu_da_zero(self):
        """(x + 2)(x + 7) = (x + 3)(x + 5): produsele diferă (14 și 15), soluția e 1, nu 0."""
        self.assertEqual(valoare("(x + 2)(x + 7)", 1), valoare("(x + 3)(x + 5)", 1))
        self.assertNotEqual(valoare("(x + 2)(x + 7)", 0), valoare("(x + 3)(x + 5)", 0))


if __name__ == "__main__":
    unittest.main()
