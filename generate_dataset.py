import pandas as pd

# List of common medications with codes
medications = [
    ("Amoxicilina", "AMX"),
    ("Ibuprofeno", "IBU"),
    ("Paracetamol", "PAR"),
    ("Diclofenac", "DIC"),
    ("Omeprazol", "OME"),
    ("Loratadina", "LOR"),
    ("Cetirizina", "CET"),
    ("Prednisona", "PRE"),
    ("Azitromicina", "AZI"),
    ("Clindamicina", "CLI"),
    ("Enalapril", "ENA"),
    ("Losartan", "LOS"),
    ("Simvastatina", "SIM"),
    ("Metformina", "MET"),
    ("Insulina", "INS"),
    ("Aspirina", "ASP"),
    ("Warfarina", "WAR"),
    ("Furosemida", "FUR"),
    ("Digoxina", "DIG"),
    ("Captopril", "CAP"),
]

doses = ["250mg", "500mg", "600mg", "750mg", "1g"]
forms = ["comp", "caps", "iny", "sol"]
quantities = ["x10", "x14", "x20", "x30"]

data = []
for i in range(100):
    med = medications[i % len(medications)]
    dose = doses[i % len(doses)]
    form = forms[i % len(forms)]
    qty = quantities[i % len(quantities)]
    
    # Generate correct code
    code = f"{med[1]}{dose.replace('mg','').replace('g','000')}{qty.replace('x','')}"
    if "clav" in med[0].lower():  # For combinations
        code += "CLV"
    
    # Generate OCR query with variations
    query = f"{med[0].lower()[:4]} {dose} {form} {qty}"  # Abbreviated
    if i % 10 == 0:  # Add typos
        query = query.replace("a", "o")  # Simple typo
    if i % 20 == 0:
        query = query.replace("mg", "mgr")  # OCR error
    
    data.append({"query": query, "codigo_correcto": code})

df = pd.DataFrame(data)
df.to_csv("data/evaluation_dataset.csv", index=False)
