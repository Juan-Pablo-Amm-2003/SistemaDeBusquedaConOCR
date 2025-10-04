import pyodbc
import numpy as np
import faiss
import pickle
from sentence_transformers import SentenceTransformer
import re
import os
from tqdm import tqdm

def norm(s: str) -> str:
    s = re.sub(r"[^A-Za-z0-9 ÁÉÍÓÚÑáéíóúñ./-]", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()

CS = ("DRIVER={ODBC Driver 18 for SQL Server};"
      "SERVER=localhost;DATABASE=alfabeta;"
      "Trusted_Connection=yes;Encrypt=no;TrustServerCertificate=yes;")

# Setear variables para HF
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

if __name__ == "__main__":
    print("Cargando modelo de embeddings...")
    # Try fine-tuned model first, fallback to base
    model_dir = "models/fine_tuned"
    base_model_name = "sentence-transformers/all-MiniLM-L6-v2"
    
    if os.path.exists(model_dir):
        print(f"Using fine-tuned model: {model_dir}")
        model = SentenceTransformer(model_dir)
    else:
        print(f"Using base model: {base_model_name}")
        model = SentenceTransformer(base_model_name)