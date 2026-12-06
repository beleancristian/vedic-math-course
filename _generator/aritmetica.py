"""Evaluator aritmetic sigur pentru enunțuri și egalități din fișe.

Acceptă doar numere, + − × ÷ · ** și paranteze (plus ², ³, √, ∛ transformate înainte).
Orice altceva (litere, nume, apeluri) dă ``None``. Nu folosește ``eval``.
"""
import ast
import operator
import re

_OPERATII = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
             ast.Div: operator.truediv, ast.Pow: operator.pow}
_UNARE = {ast.USub: operator.neg, ast.UAdd: operator.pos}


def normalizeaza(text):
    """Aduce notația din fișe la Python: − × ÷ · , ² ³ √ ∛."""
    e = text.strip().strip(" .,;:")
    e = e.replace("−", "-").replace("×", "*").replace("÷", "/").replace("·", "*")
    e = re.sub(r"(\d),(\d)", r"\1.\2", e)
    e = re.sub(r"(\d+(?:\.\d+)?)²", r"(\1)**2", e)
    e = re.sub(r"(\d+(?:\.\d+)?)³", r"(\1)**3", e)
    e = re.sub(r"√\(?(\d+(?:\.\d+)?)\)?", r"(\1)**0.5", e)
    e = re.sub(r"∛\(?(\d+(?:\.\d+)?)\)?", r"(\1)**(1/3)", e)
    return e


def _nod(n):
    if isinstance(n, ast.Expression):
        return _nod(n.body)
    if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
        return float(n.value)
    if isinstance(n, ast.BinOp) and type(n.op) in _OPERATII:
        return _OPERATII[type(n.op)](_nod(n.left), _nod(n.right))
    if isinstance(n, ast.UnaryOp) and type(n.op) in _UNARE:
        return _UNARE[type(n.op)](_nod(n.operand))
    raise ValueError("expresie neacceptată")


def evalueaza(text):
    """Valoarea numerică a unui text aritmetic, sau ``None`` dacă textul nu e pur aritmetic."""
    e = normalizeaza(text)
    if not e or not re.fullmatch(r"[\d\s+\-*/().]+", e):
        return None
    try:
        return _nod(ast.parse(e, mode="eval"))
    except (SyntaxError, ValueError, ZeroDivisionError, OverflowError, RecursionError):
        return None
