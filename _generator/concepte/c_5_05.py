"""5.05 - Ecuații speciale: când ce e la fel pe ambele părți poate fi zero, îl faci zero (Śūnyaṁ Sāmyasamuccaye)."""
from fractions import Fraction

from nucleu import concept


def _termen(k, a):
    """kx + a scris ca în fișe: "x + 3", "2x − 5"."""
    x = "x" if k == 1 else f"{k}x"
    return f"{x} + {a}" if a > 0 else f"{x} − {-a}"


def _nr(v):
    """Un întreg cu semnul minus din fișe (−4)."""
    return f"−{-v}" if v < 0 else str(v)


def _f(v):
    """Factor într-un produs: negativele între paranteze, (−7) × (−2)."""
    return f"({_nr(v)})" if v < 0 else str(v)


def _verifica(stanga, dreapta, x, alt_x):
    """Verificarea prin înlocuire: la x cele două părți sunt egale (fără împărțire la zero),
    iar la alte valori nu sunt (deci ecuația nu e o identitate și x e chiar soluția)."""
    x = Fraction(x)
    assert stanga(x) == dreapta(x), "soluția nu verifică ecuația"
    assert any(_diferite(stanga, dreapta, Fraction(v)) for v in alt_x), "ecuația e o identitate"


def _diferite(stanga, dreapta, v):
    try:
        return stanga(v) != dreapta(v)
    except ZeroDivisionError:
        return False


def _ex(enunt, x, pas):
    return {"enunt": enunt, "raspuns": f"x = {_nr(x)} ({pas})"}


def _factor_comun(rng, hi_p):
    """m(x + p) = n(x + p), m ≠ n: ce e la fel pe ambele părți e x + p, deci x + p = 0."""
    m, n = rng.sample(range(2, 10), 2)
    p = rng.choice([v for v in range(-hi_p, hi_p + 1) if v])
    _verifica(lambda x: m * (x + p), lambda x: n * (x + p), -p, (0, 1, 2))
    return _ex(f"{m}({_termen(1, p)}) = {n}({_termen(1, p)})", -p, f"{_termen(1, p)} = 0")


def _produs(rng, cu_semne, hi_prod):
    """(x + a)(x + b) = (x + c)(x + d) cu a·b = c·d și a + b ≠ c + d: x = 0."""
    while True:
        a, b, c, d = (rng.choice([v for v in range(-12, 13) if v] if cu_semne else range(1, 13)) for _ in range(4))
        if a * b != c * d or a + b == c + d or abs(a * b) > hi_prod or a == b or c == d:
            continue
        if cu_semne and min(a, b, c, d) > 0:
            continue
        break
    _verifica(lambda x: (x + a) * (x + b), lambda x: (x + c) * (x + d), 0, (1, 2, -1))
    st = f"({_termen(1, a)})({_termen(1, b)})"
    dr = f"({_termen(1, c)})({_termen(1, d)})"
    pas = f"{_f(a)} × {_f(b)} și {_f(c)} × {_f(d)} dau amândouă {_nr(a * b)}"
    return _ex(f"{st} = {dr}", 0, pas)


def _sume_egale(rng):
    """(kx + a)/(kx + b) = (kx + c)/(kx + d) cu a + c = b + d, a ≠ b, b ≠ d:
    suma numărătorilor e aceeași cu suma numitorilor, deci 2kx + a + c = 0."""
    while True:
        k = rng.choice((1, 1, 2))
        a, b, c = (rng.choice([v for v in range(-9, 10) if v]) for _ in range(3))
        d = a + c - b
        if d == 0 or abs(d) > 9 or a == b or b == d or a == c or a + c == 0 or (a + c) % (2 * k):
            continue
        break
    x = -(a + c) // (2 * k)
    _verifica(lambda v: (k * v + a) / (k * v + b), lambda v: (k * v + c) / (k * v + d), x, (x + 1, x + 2, x + 3))
    enunt = f"({_termen(k, a)})/({_termen(k, b)}) = ({_termen(k, c)})/({_termen(k, d)})"
    return _ex(enunt, x, f"{_termen(2 * k, a + c)} = 0")


def _acelasi_numarator(rng):
    """m/(kx + a) + m/(jx + b) = 0: numărătorii sunt la fel, deci suma numitorilor e zero."""
    while True:
        m = rng.randint(1, 9)
        k, j = rng.choice(((1, 1), (1, 1), (1, 2), (2, 1), (2, 3), (3, 1)))
        a, b = (rng.choice([v for v in range(-9, 10) if v]) for _ in range(2))
        if (a + b) % (k + j) or a + b == 0:
            continue
        x = -(a + b) // (k + j)
        if k * x + a == 0:
            continue
        break
    _verifica(lambda v: Fraction(m) / (k * v + a) + Fraction(m) / (j * v + b), lambda v: 0, x, (x + 1, x + 2, x + 3))
    enunt = f"{m}/({_termen(k, a)}) + {m}/({_termen(j, b)}) = 0"
    return _ex(enunt, x, f"{_termen(k + j, a + b)} = 0")


def _patru_fractii(rng, deghizat):
    """1/(x + a) + 1/(x + b) = 1/(x + c) + 1/(x + d) cu a + b = c + d, a ≠ b, c ≠ d, {a, b} ≠ {c, d}:
    2x + a + b = 0. Deghizat: două fracții trec de partea cealaltă cu minus."""
    while True:
        a, b, c = (rng.choice([v for v in range(-12, 13) if v]) for _ in range(3))
        d = a + b - c
        if d == 0 or abs(d) > 12 or a == b or c == d or {a, b} == {c, d} or (a + b) % 2 or a + b == 0:
            continue
        break
    x = -(a + b) // 2
    f = lambda v, t: Fraction(1) / (v + t)  # noqa: E731
    _verifica(lambda v: f(v, a) + f(v, b), lambda v: f(v, c) + f(v, d), x, (x + 1, x + 3, x + 5))
    if deghizat:
        enunt = f"1/({_termen(1, a)}) − 1/({_termen(1, c)}) = 1/({_termen(1, d)}) − 1/({_termen(1, b)})"
    else:
        enunt = f"1/({_termen(1, a)}) + 1/({_termen(1, b)}) = 1/({_termen(1, c)}) + 1/({_termen(1, d)})"
    return _ex(enunt, x, f"{_termen(2, a + b)} = 0")


def _cuburi(rng):
    """(x + a)³ + (x + b)³ = 2(x + m)³ cu m = (a + b) ÷ 2, a ≠ b: x + m = 0."""
    while True:
        a, b = (rng.choice([v for v in range(-15, 16) if v]) for _ in range(2))
        if a == b or (a + b) % 2 or a + b == 0:
            continue
        break
    m = (a + b) // 2
    _verifica(lambda v: (v + a) ** 3 + (v + b) ** 3, lambda v: 2 * (v + m) ** 3, -m, (0, 1, 2))
    enunt = f"({_termen(1, a)})³ + ({_termen(1, b)})³ = 2({_termen(1, m)})³"
    return _ex(enunt, -m, f"{_termen(1, m)} = 0")


@concept("5.05")
def ex_5_05(nivel, rng, i=0):
    """Ecuații speciale, rezolvate prin observare. Generatorul dă doar ecuații la care regula chiar se aplică
    și verifică fiecare soluție prin înlocuire (plus că ecuația nu e o identitate). Toate soluțiile sunt întregi.

    Ușor, pe rând (i % 2): factor comun m(x + p) = n(x + p), m ≠ n în 2..9, p în −9..9 fără 0 (x = −p);
          produs (x + a)(x + b) = (x + c)(x + d), a, b, c, d în 1..12, a·b = c·d ≤ 72, a + b ≠ c + d, a ≠ b, c ≠ d (x = 0).
    Mediu, pe rând (i % 3): sumele egale (kx + a)/(kx + b) = (kx + c)/(kx + d), k în {1, 2}, a..d în −9..9 fără 0,
          a + c = b + d, a ≠ b, b ≠ d, a ≠ c (2kx + a + c = 0); același numărător m/(kx + a) + m/(jx + b) = 0
          (suma numitorilor e zero); produs cu semne (a..d în −12..12 fără 0, cel puțin unul negativ, |a·b| ≤ 72).
    Greu, pe rând (i % 3): patru fracții 1/(x + a) + 1/(x + b) = 1/(x + c) + 1/(x + d), a + b = c + d,
          a ≠ b, c ≠ d, {a, b} ≠ {c, d}, a..d în −12..12 fără 0 (2x + a + b = 0); aceeași ecuație deghizată,
          cu câte o fracție trecută dincolo cu minus; cuburi (x + a)³ + (x + b)³ = 2(x + m)³, m = (a + b) ÷ 2, a ≠ b.
    Oral, pe rând (i % 2): factor comun cu p în −5..5; produs cu a..d în 1..12 și a·b ≤ 24.
    Răspunsul: x, cu pasul-cheie în paranteză (ce se face zero).
    """
    if nivel == "usor":
        return _factor_comun(rng, 9) if i % 2 == 0 else _produs(rng, False, 72)
    if nivel == "oral":
        return _factor_comun(rng, 5) if i % 2 == 0 else _produs(rng, False, 24)
    if nivel == "mediu":
        return (_sume_egale, _acelasi_numarator, lambda r: _produs(r, True, 72))[i % 3](rng)
    familie = i % 3
    if familie == 2:
        return _cuburi(rng)
    return _patru_fractii(rng, deghizat=familie == 1)
