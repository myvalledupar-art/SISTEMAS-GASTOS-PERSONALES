from db_config import conectar_bd

def insertar_transaccion(tipo, monto, categoria, descripcion, fecha, id_usuario):
    try:
        conexion = conectar_bd()
        cursor = conexion.cursor()

        query = """
        INSERT INTO transacciones (tipo, monto, categoria, descripcion, fecha, id_usuario)
        VALUES (?, ?, ?, ?, ?, ?)
        """
        cursor.execute(query, (tipo, monto, categoria, descripcion, fecha, id_usuario))
        conexion.commit()

        print("✅ Transacción insertada con éxito.")
    except Exception as e:
        print(f"❌ Error al insertar la transacción: {e}")
    finally:
        cursor.close()
        conexion.close()


def consultar_transacciones(id_usuario):
    conexion = conectar_bd()
    if not conexion:
        return

    cursor = conexion.cursor()
    cursor.execute("""
        SELECT fecha, tipo, monto, categoria, descripcion
        FROM transacciones 
        WHERE id_usuario = ?
        ORDER BY fecha DESC
    """, (id_usuario,))

    transacciones = cursor.fetchall()

    if transacciones:
        print("\n📋 Historial de transacciones:")
        for fila in transacciones:
            fecha, tipo, monto, categoria, descripcion = fila
            print(f"- {fecha} | {tipo} | ${monto} | {categoria} | {descripcion}")
    else:
        print("⚠️ No se encontraron transacciones para este usuario.")

    conexion.close()


def editar_transaccion(id_transaccion, nuevos_datos, id_usuario):
    try:
        conexion = conectar_bd()
        cursor = conexion.cursor()

        query = """
        UPDATE transacciones
        SET tipo = ?, monto = ?, categoria = ?, descripcion = ?
        WHERE id_transaccion = ? AND id_usuario = ?
        """
        valores = (
            nuevos_datos['tipo'],
            nuevos_datos['monto'],
            nuevos_datos['categoria'],
            nuevos_datos['descripcion'],
            id_transaccion,
            id_usuario
        )
        cursor.execute(query, valores)
        conexion.commit()

        if cursor.rowcount > 0:
            print("✅ Transacción actualizada con éxito.")
        else:
            print("⚠️ No se encontró la transacción con ese ID para el usuario.")
    except Exception as e:
        print(f"❌ Error al editar transacción: {e}")
    finally:
        cursor.close()
        conexion.close()


def eliminar_transaccion(id_transaccion):
    try:
        conexion = conectar_bd()
        cursor = conexion.cursor()

        query = "DELETE FROM transacciones WHERE id_transaccion = ?"
        cursor.execute(query, (id_transaccion,))
        conexion.commit()

        print(f"🗑️ Transacción {id_transaccion} eliminada con éxito.")
    except Exception as e:
        print(f"❌ Error al eliminar la transacción: {e}")
    finally:
        cursor.close()
        conexion.close()


