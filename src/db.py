import pyodbc
import re
from Levenshtein import distance as lev
from .normalization.normalizer import normalize_text

CS = ("DRIVER={ODBC Driver 18 for SQL Server};"
      "SERVER=localhost;"
      "DATABASE=alfabeta;"
      "Trusted_Connection=yes;"
      "Encrypt=no;TrustServerCertificate=yes;")

__all__ = ["get_conn", "search_by_name", "get_by_codigo", "search_fuzzy"]

def get_conn():
    return pyodbc.connect(CS)

def _norm(s: str) -> str:
    return normalize_text(s)

def search_by_name(q: str, k: int = 10):
    """
    Búsqueda LIKE por nombre.
    """
    qn = _norm(q)
    with get_conn() as cn:
        cur = cn.cursor()
        cur.execute("""
            SELECT TOP (?) codigo, nombre, precio
            FROM dbo.medicamentos WITH (INDEX(IX_meds_nombre))
            WHERE nombre LIKE '%' + ? + '%'
            ORDER BY nombre
        """, k, qn)
        return cur.fetchall()

def get_by_codigo(codigo: str):
    """
    Busca por código o troquel exacto.
    """
    with get_conn() as cn:
        cur = cn.cursor()
        # Intentar por código primero, luego troquel
        r = cur.execute("""
            SELECT codigo, nombre, precio
            FROM dbo.medicamentos WHERE codigo = ?
        """, codigo).fetchone()
        if r:
            return r
        return cur.execute("""
            SELECT codigo, nombre, precio
            FROM dbo.medicamentos WHERE troquel = ?
        """, codigo).fetchone()

def search_fuzzy(q: str, k: int = 10):
    """
    Búsqueda fuzzy con DIFFERENCE >= 3 o LIKE fallback.
    """
    qn = _norm(q)
    with get_conn() as cn:
        cur = cn.cursor()
        # Intentar DIFFERENCE primero
        cur.execute("""
            SELECT TOP (?) codigo, nombre, precio
            FROM dbo.medicamentos
            WHERE DIFFERENCE(nombre, ?) >= 3
            ORDER BY nombre
        """, k, qn)
        results = cur.fetchall()
        if results:
            return results
        # Fallback a LIKE
        return search_by_name(q, k)
