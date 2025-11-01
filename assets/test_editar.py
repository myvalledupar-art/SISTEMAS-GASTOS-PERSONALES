from utils import editar_transaccion

# Diccionario con los nuevos datos que querémos aplicar
nuevos_datos = {
    'tipo': 'Ingreso',
    'monto': 85000,
    'categoria': 'Freelance',
    'descripcion': 'Pago por diseño web actualizado'
}

# Reemplazá el ID por uno real que exista en la tabla transacciones
editar_transaccion(5, nuevos_datos)

