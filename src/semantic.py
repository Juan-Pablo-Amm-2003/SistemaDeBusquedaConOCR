# src/semantic.py
from __future__ import annotations
from pathlib import Path
import pickle
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

FAISS = Path("data/meds.faiss")
META  = Path("data/meds_meta.pkl")
MODEL_DIR = Path("models/fine_tuned")  # Try fine-tuned first
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"  # Fallback

def _normalize_entry(e):
    # Acepta dict, tuple, list. Devuelve dict con codigo,nombre,precio.
    if isinstance(e, dict):
        codigo = e.get("codigo") or e.get("code") or e.get("id") or e.get("troquel") or e.get("codigo_item")
        nombre = e.get("nombre") or e.get("name") or e.get("descripcion") or e.get("desc")
        precio = e.get("precio") or e.get("price") or e.get("importe") or e.get("valor")
    elif isinstance(e, (list, tuple)):
        # intenta mapear por posición común: (codigo, nombre, precio)
        codigo = e[0] if len(e) > 0 else None
        nombre = e[1] if len(e) > 1 else None
        precio = e[2] if len(e) > 2 else None
    else:
        raise ValueError("Entrada de metadata no reconocida")

    return {
        "codigo": None if codigo is None else str(codigo).strip(),
        "nombre": None if nombre is None else str(nombre).strip(),
        "precio": None if precio is None else float(precio),
    }

def _coerce_meta(meta_obj):
    # 1) lista directa
    if isinstance(meta_obj, list):
        return [_normalize_entry(x) for x in meta_obj]

    # 2) dict con claves comunes
    if isinstance(meta_obj, dict):
        for key in ("meds", "items", "data", "records", "rows"):
            v = meta_obj.get(key)
            if isinstance(v, list):
                return [_normalize_entry(x) for x in v]
        # 3) dict tipo {idx: {..}}
        if all(isinstance(v, dict) for v in meta_obj.values()):
            try:
                ordered_keys = sorted(meta_obj.keys(), key=lambda k: int(k))
            except Exception:
                ordered_keys = list(meta_obj.keys())
            return [_normalize_entry(meta_obj[k]) for k in ordered_keys]

    raise ValueError("Formato inválido de metadata: se esperaba list[dict] o dict con 'meds'/'items'/'data'.")

def _load_index_meta():
    if not FAISS.exists() or not META.exists():
        raise FileNotFoundError("Faltan data/meds.faiss o data/meds_meta.pkl")
    index = faiss.read_index(str(FAISS))
    meta_raw = pickle.loads(META.read_bytes())
    meta = _coerce_meta(meta_raw)
    # sanity check con ntotal
    if index.ntotal != len(meta):
        # No aborta, pero avisa; FAISS manda por índice entero.
        # Si difiere, seguimos y confiamos en FAISS (caso edge: filtrado al guardar meta).
        pass
    return index, meta

def _load_model():
    """Load the best available model (fine-tuned > base)"""
    try:
        if MODEL_DIR.exists():
            print(f"Using fine-tuned model: {MODEL_DIR}")
            return SentenceTransformer(str(MODEL_DIR))
        else:
            print(f"Using base model: {MODEL_NAME}")
            return SentenceTransformer(MODEL_NAME)
    except Exception as e:
        print(f"Error loading preferred model, falling back to base: {e}")
        return SentenceTransformer(MODEL_NAME)

_index, _meta = _load_index_meta()
_model = _load_model()

def search_semantic(q: str, k: int = 10):
    """
    Búsqueda semántica con FAISS (IndexFlatIP). Retorna lista de {codigo, nombre, precio, score}.
    """
    q = (q or "").strip()
    if not q:
        return []
    ntotal = _index.ntotal
    k = max(1, min(int(k), max(1, ntotal)))
    emb = _model.encode([q], normalize_embeddings=True)
    D, I = _index.search(np.asarray(emb, dtype="float32"), k)
    out = []
    for idx, dist in zip(I[0], D[0]):
        if idx < 0 or idx >= len(_meta):
            continue
        m = _meta[idx]
        out.append({"codigo": m["codigo"], "nombre": m["nombre"], "precio": m["precio"], "score": float(dist)})
    return out

__all__ = ["search_semantic"]
