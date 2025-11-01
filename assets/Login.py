from db_config import conectar_bd
from dashboard import mostrar_dashboard  # 👈 Esta línea importa la función

def login_usuario(correo, contraseña):
    conexion = conectar_bd()
    if not conexion:
        return

    cursor = conexion.cursor()
    cursor.execute("""
        SELECT u.nombre, r.nombre_rol
        FROM usuarios u
        JOIN roles r ON u.id_rol = r.id_rol
        WHERE u.correo = ? AND u.contraseña = ?
    """, (correo, contraseña))

    resultado = cursor.fetchone()

    if resultado:
        nombre, rol = resultado
        print(f"✅ Bienvenido {nombre} ({rol})")
        if rol.lower() == "administrador":
            print("🔧 Acceso completo al sistema")
        elif rol.lower() == "consulta":
            print("👀 Acceso solo de lectura")

        mostrar_dashboard(rol)  # 👈 Aquí se muestra el dashboard según el rol

    else: 
        print("❌ Usuario o contraseña incorrectos")

    conexion.close()


  
