import pickle
import pyodbc

CS = ("DRIVER={ODBC Driver 18 for SQL Server};"
      "SERVER=localhost;DATABASE=alfabeta;"
      "Trusted_Connection=yes;Encrypt=no;TrustServerCertificate=yes;")

# Load old meta
with open("data/meds_meta.pkl", "rb") as f:
    old_meta = pickle.load(f)

# Get meds from DB
with pyodbc.connect(CS) as cn:
    meds = cn.cursor().execute("SELECT codigo, nombre FROM dbo.medicamentos").fetchall()

# Create new meta
meds_data = [{"codigo": str(cod), "nombre": nombre.strip()} for cod, nombre in meds]
new_meta = {"meds": meds_data, "dim": old_meta["dim"]}

# Save
with open("data/meds_meta.pkl", "wb") as f:
    pickle.dump(new_meta, f)

print("Meta actualizada!")
