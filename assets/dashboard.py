def mostrar_dashboard(rol):
    print("\n📊 Dashboard del sistema")

    if rol.lower() == "administrador":
        print("🔧 Opciones disponibles:")
        print("- Registrar transacción")
        print("- Editar transacción")
        print("- Eliminar transacción")
        print("- Ver reportes")
        print("- Configurar alertas")
    elif rol.lower() == "consulta":
        print("👀 Opciones disponibles:")
        print("- Ver transacciones")
        print("- Ver reportes")
    else:
        print("❌ Rol no reconocido")
