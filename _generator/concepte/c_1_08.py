"""1.08 - Separarea numerelor: tai un număr lung în bucăți de două cifre și lucrezi pe fiecare bucată."""
from nucleu import concept


def _cu_transport_intern(x, y):
    """Adevărat dacă adunarea x + y (numere de două cifre) are transport de la unități."""
    return x % 10 + y % 10 >= 10


def _cu_imprumut_intern(x, y):
    """Adevărat dacă scăderea x − y (numere de două cifre) are împrumut la unități."""
    return x % 10 < y % 10


@concept("1.08")
def ex_1_08(nivel, rng, i=0):
    """Separarea numerelor: abcd = ab | cd, fiecare bucată calculată singură, de la stânga.

    Ușor: abcd + efgh (ambele în 1011..8999, fără 0 final), cu ab + ef sub 100 și cd + gh sub 100
          (tăietura nu primește transport), iar cel puțin o bucată are transport în interiorul ei (45 + 38).
    Mediu: pe rând (i % 2): 2 × abcd cu ab în 10..99 și cd în 10..49 (dublul bucății din dreapta rămâne
           de două cifre); abcd − efgh cu ab > ef și cd > gh (tăietura nu cere împrumut) și cel puțin
           o bucată cu împrumut în interiorul ei (54 − 26).
    Greu: trei familii, pe rând (i % 3): abcd + efgh cu cd + gh cel puțin 100 (bucata din dreapta trece
          peste tăietură, ca 56 + 64) și ab + ef + 1 sub 100; 2 × abcd cu cd în 50..99 (tot cu depășire);
          k × abcd cu k în 3..5, ab în 10..99 și cd de două cifre, cu k × cd sub 100 (fără depășire).
    Oral: 2 × abc cu a în 1..9 și bc în 10..49.
    Nicăieri 0 ca ultimă cifră a unui număr din enunț.
    """
    def bucata(lo=10, hi=99):
        while True:
            x = rng.randint(lo, hi)
            if x % 10:
                return x

    if nivel == "oral":
        a, bc = rng.randint(1, 9), bucata(10, 49)
        n = 100 * a + bc
        return {"enunt": f"2 × {n}", "raspuns": str(2 * n)}
    if nivel == "usor":
        while True:
            ab, cd, ef, gh = rng.randint(10, 89), bucata(), rng.randint(10, 89), bucata()
            if (ab + ef < 100 and cd + gh < 100
                    and (_cu_transport_intern(ab, ef) or _cu_transport_intern(cd, gh))):
                x, y = 100 * ab + cd, 100 * ef + gh
                return {"enunt": f"{x} + {y}", "raspuns": str(x + y)}
    if nivel == "mediu":
        if i % 2 == 0:
            n = 100 * rng.randint(10, 99) + bucata(10, 49)
            return {"enunt": f"2 × {n}", "raspuns": str(2 * n)}
        while True:
            ab, cd, ef, gh = rng.randint(20, 99), bucata(), rng.randint(10, 89), bucata()
            if (ab > ef and cd > gh
                    and (_cu_imprumut_intern(ab, ef) or _cu_imprumut_intern(cd, gh))):
                x, y = 100 * ab + cd, 100 * ef + gh
                return {"enunt": f"{x} − {y}", "raspuns": str(x - y)}
    familie = i % 3
    if familie == 0:
        while True:
            ab, cd, ef, gh = rng.randint(10, 88), bucata(), rng.randint(10, 88), bucata()
            if cd + gh >= 100 and ab + ef + 1 < 100:
                x, y = 100 * ab + cd, 100 * ef + gh
                return {"enunt": f"{x} + {y}", "raspuns": str(x + y)}
    if familie == 1:
        n = 100 * rng.randint(10, 99) + bucata(50, 99)
        return {"enunt": f"2 × {n}", "raspuns": str(2 * n)}
    k = rng.randint(3, 5)
    n = 100 * rng.randint(10, 99) + bucata(10, 99 // k)
    return {"enunt": f"{k} × {n}", "raspuns": str(k * n)}
