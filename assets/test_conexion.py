from db_config import conectar_bd

conexion = conectar_bd()

if conexion:
    cursor = conexion.cursor()
    cursor.execute("SELECT name FROM sys.tables")
    tablas = cursor.fetchall()
    print("📋 Tablas encontradas:")
    for tabla in tablas:
        print("-", tabla[0])
    conexion.close()
