"""Teste pentru 3.10 - Verificarea împărțirii prin suma cifrelor. Rulare: ``python -X utf8 -m unittest test_c_3_10 -q``."""
import re
import unittest

from generator import genereaza


def _rad(n):
    return 9 if n % 9 == 0 else n % 9


def _citeste(enunt):
    """(D, d, q, r) din „D ÷ d face q rest r..." sau „D ÷ d face q fără rest..."."""
    m = re.match(r"(\d+) ÷ (\d+) face (\d+)(?: rest (\d+)| fără rest)\.", enunt)
    D, d, q, r = m.groups()
    return int(D), int(d), int(q), int(r or 0)


class Test_3_10(unittest.TestCase):

    def test_usor_si_mediu_jumatate_corecte_iar_greselile_se_prind(self):
        for nivel, (Dlo, Dhi), (dlo, dhi) in (("usor", (100, 999), (2, 8)), ("mediu", (1000, 9999), (11, 99))):
            corecte = 0
            for e in genereaza("3.10", nivel, 30, seed=3):
                D, d, q, r = _citeste(e["enunt"])
                self.assertTrue(Dlo <= D <= Dhi and dlo <= d <= dhi, e)
                self.assertTrue(d % 9 and d % 10, e)
                self.assertLess(r, d, e)
                stanga = _rad(_rad(q) * _rad(d) + _rad(r))
                if (q, r) == divmod(D, d):
                    corecte += 1
                    self.assertEqual(e["raspuns"], f"da (verificare: {stanga} și {_rad(D)})", e)
                else:
                    self.assertNotEqual(stanga, _rad(D), e)  # verificarea prinde greșeala
                    self.assertEqual(len(str(q)), len(str(D // d)), e)
                    self.assertEqual(e["raspuns"], f"nu (verificare: {stanga} și {_rad(D)})", e)
            self.assertEqual(corecte, 15, nivel)

    def test_greu_greselile_scapa_verificarii(self):
        familii, corecte = set(), 0
        for e in genereaza("3.10", "greu", 30, seed=3):
            D, d, q, r = _citeste(e["enunt"])
            self.assertTrue(10000 <= D <= 99999 and 11 <= d <= 99 and d % 10, e)
            self.assertEqual(_rad(_rad(q) * _rad(d) + _rad(r)), _rad(D), e)  # verificarea iese la toate
            qc, rc = divmod(D, d)
            if (q, r) == (qc, rc):
                corecte += 1
                self.assertEqual(e["raspuns"], "da", e)
                continue
            corect = f"{qc} rest {rc}" if rc else f"{qc} fără rest"
            self.assertTrue(e["raspuns"].startswith(f"nu, corect e {corect} ("), e)
            if r >= d:
                familii.add("rest_mare")
                self.assertEqual(q * d + r, D, e)
            elif d % 9 == 0:
                familii.add("multiplu_9")
                self.assertEqual(r, rc, e)
                self.assertEqual(len(str(q)), len(str(qc)), e)
            else:
                familii.add("inversate")
                self.assertEqual(sorted(str(q)), sorted(str(qc)), e)
                self.assertEqual(r, rc, e)
        self.assertEqual(corecte, 15)
        self.assertEqual(familii, {"rest_mare", "multiplu_9", "inversate"})

    def test_oral_cifra_de_control(self):
        for e in genereaza("3.10", "oral", 15, seed=3):
            q, d, r = [int(x) for x in re.findall(r"\d+", e["enunt"])]
            self.assertTrue(11 <= q <= 99 and 2 <= d <= 9 and 1 <= r < d, e)
            self.assertEqual(int(re.match(r"\d+", e["raspuns"]).group(0)), _rad(q * d + r), e)


if __name__ == "__main__":
    unittest.main()
