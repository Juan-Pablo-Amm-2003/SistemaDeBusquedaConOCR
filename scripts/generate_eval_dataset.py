import pandas as pd
import random
from faker import Faker
from src.db import get_by_codigo

fake = Faker('es_ES')

# 1. Generar queries realistas para 500 medicamentos
def generate_queries():
    """
    Genera 3 variantes por medicamento (exacto, typo, semántica)
    """
    queries = []
    with open("data/meds_meta.pkl", "rb") as f:
        meta = pickle.load(f)["meds"]
    
    sample = random.sample(meta, min(500, len(meta)))
    
    for med in sample:
        # Query exacta
        queries.append({
            "query": med["nombre"],
            "codigo_correcto": med["codigo"],
            "tipo": "exacta"
        })
        
        # Query con typo (insert/delete/substitute 1-2 chars)
        nombre = med["nombre"]
        if len(nombre) > 5:
            pos = random.randint(0, len(nombre)-1)
            typo = nombre[:pos] + random.choice(['x', nombre[pos+1:]]) + nombre[pos+1:]
            queries.append({
                "query": typo,
                "codigo_correcto": med["codigo"],
                "tipo": "typo"
            })
        
        # Query semántica (ej: "antibiotico amoxicilina")
        if "amox" in nombre.lower():
            queries.append({
                "query": "antibiotico amoxicilina",
                "codigo_correcto": med["codigo"],
                "tipo": "semantica"
            })
    
    return queries

# 2. Guardar dataset
dataset = generate_queries()
pd.DataFrame(dataset).to_csv("data/eval_dataset.csv", index=False)
print(f"Dataset generado: {len(dataset)} queries en data/eval_dataset.csv")
