from utils import insertar_transaccion, consultar_transacciones, editar_transaccion, eliminar_transaccion

def mostrar_menu():
    print("\n📋 MENÚ DE GASTOS PERSONALES")
    print("1. Insertar transacción")
    print("2. Consultar transacciones")
    print("3. Editar transacción")
    print("4. Eliminar transacción")
    print("5. Salir")

def pedir_datos_transaccion():
    tipo = input("Tipo (Ingreso/Egreso): ")
    monto = float(input("Monto: "))
    categoria = input("Categoría: ")
    descripcion = input("Descripción: ")
    fecha = input("Fecha (YYYY-MM-DD): ")
    id_usuario = int(input("ID Usuario: "))
    return tipo, monto, categoria, descripcion, fecha, id_usuario

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccioná una opción (1-5): ")

        if opcion == "1":
            print("\n📝 Insertar nueva transacción")
            try:
                tipo, monto, categoria, descripcion, fecha, id_usuario = pedir_datos_transaccion()
                insertar_transaccion(tipo, monto, categoria, descripcion, fecha, id_usuario)
            except ValueError:
                print("❌ Error: Verificá que el monto y el ID sean números válidos.")

        elif opcion == "2":
            print("\n🔍 Consultar transacciones")
            try:
                id_usuario = int(input("ID Usuario: "))
                consultar_transacciones(id_usuario)
            except ValueError:
                print("❌ Error: El ID debe ser un número entero.")

        elif opcion == "3":
            print("\n✏️ Editar transacción")
            try:
                id_usuario = int(input("ID Usuario: "))
                id_transaccion = int(input("ID de la transacción a editar: "))
                nuevos_datos = {
                    'tipo': input("Nuevo tipo: "),
                    'monto': float(input("Nuevo monto: ")),
                    'categoria': input("Nueva categoría: "),
                    'descripcion': input("Nueva descripción: ")
                }
                editar_transaccion(id_transaccion, nuevos_datos, id_usuario)
            except ValueError:
                print("❌ Error: Verificá que el ID y el monto sean válidos.")

        elif opcion == "4":
            print("\n🗑️ Eliminar transacción")
            try:
                
                id_transaccion = int(input("ID de la transacción a eliminar: "))
                eliminar_transaccion(id_transaccion)
            except ValueError:
                print("❌ Error: El ID debe ser un número entero.")

        elif opcion == "5":
            print("\n👋 ¡Hasta luego, Adm Angelo el dueño del Sistema...!")
            break

        else:
            print("❌ Opción inválida. Intentá de nuevo.")

if __name__ == "__main__":
    main()
