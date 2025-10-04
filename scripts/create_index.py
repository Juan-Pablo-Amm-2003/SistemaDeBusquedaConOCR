"""
Creates a Full-Text Search index on the 'nombre' field of the 'medicamentos' table in SQL Server.

Args:
    db_config (dict): Database configuration with keys: server, database, user, password.

Returns:
    bool: True if successful, False otherwise.
"""
import pyodbc
import os

def create_fulltext_index(db_config):
    try:
        # Connection string
        conn_str = (
            f"DRIVER={{ODBC Driver 18 for SQL Server}};"
            f"SERVER={db_config.get('server', 'localhost')};"
            f"DATABASE={db_config.get('database', 'alfabeta')};"
            f"UID={db_config.get('user', 'user')};"
            f"PWD={db_config.get('password', 'password')};"
            "Encrypt=no;TrustServerCertificate=yes;"
        )
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()

        # Enable Full-Text Search if not enabled
        cursor.execute("IF NOT EXISTS (SELECT * FROM sys.fulltext_catalogs WHERE name = 'medicamentos_catalog') CREATE FULLTEXT CATALOG medicamentos_catalog;")

        # Create Full-Text Index
        index_query = """
        IF NOT EXISTS (SELECT * FROM sys.fulltext_indexes WHERE object_id = OBJECT_ID('dbo.medicamentos'))
        CREATE FULLTEXT INDEX ON dbo.medicamentos(nombre)
        KEY INDEX IX_meds_codigo
        ON medicamentos_catalog
        WITH CHANGE_TRACKING AUTO;
        """
        cursor.execute(index_query)
        conn.commit()
        print("Full-Text index created successfully on medicamentos.nombre")

        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Error creating index: {e}")
        return False

if __name__ == "__main__":
    # Load config from environment variables
    db_config = {
        'server': os.getenv('DB_SERVER', 'localhost'),
        'database': os.getenv('DB_NAME', 'alfabeta'),
        'user': os.getenv('DB_USER', 'juampi'),
        'password': os.getenv('DB_PASSWORD', 'wt.94ac7Y!AyNPa')
    }
    success = create_fulltext_index(db_config)
    if not success:
        exit(1)
