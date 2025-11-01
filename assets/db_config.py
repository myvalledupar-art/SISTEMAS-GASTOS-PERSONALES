import pyodbc

def conectar_bd():
    try:
        conexion = pyodbc.connect(
            'DRIVER={SQL Server};'
            'SERVER=LAPTOP-TGB8GHBU;'  # Cambiá si tu servidor tiene otro nombre
            'DATABASE=APPGastosPersonales;'
            'Trusted_Connection=yes;'
        )
        print("✅ Conexión exitosa a la base de datos")
        return conexion
    except Exception as e:
        print("❌ Error al conectar a la base de datos:", e)
        return None
