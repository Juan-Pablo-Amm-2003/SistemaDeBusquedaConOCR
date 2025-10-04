import pyodbc
cn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;DATABASE=alfabeta;"
    "Trusted_Connection=yes;Encrypt=no;TrustServerCertificate=yes;"
)
cur = cn.cursor()
cur.execute("SELECT COUNT(*) FROM dbo.medicamentos")
print("rows:", cur.fetchone()[0])
cur.execute("SELECT TOP 3 codigo, troquel, nombre, precio FROM dbo.medicamentos")
for r in cur.fetchall(): print(r)
cn.close()
