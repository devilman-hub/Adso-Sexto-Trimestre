"""usuarios = []

def registrar_usuario(nombre, edad, ruta , cantidad_dias, costo_total):
    
    for u in usuarios:
        if u["nombre"] == nombre:
            print(f"El usuario {nombre} ya está registrado.")
            return
        

    usuario = {nombre: nombre, "edad": edad, "ruta": ruta, "cantidad_dias": cantidad_dias, "costo_total": costo_total}
    usuarios.append(usuario)
    print(f"Usuario {nombre} registrado con éxito.")


    def mostrar_usuarios():
        if not usuarios:
            print("No hay usuarios registrados.")
            return
        
        print("Usuarios registrados:")
        for u in usuarios:
            print(f"Nombre: {u['nombre']}, Edad: {u['edad']}, Ruta: {u['ruta']}, Cantidad de días: {u['cantidad_dias']}, Costo total: {u['costo_total']}")"""

"""""-------------------------------------------------------------------------------------"""

# Diccionario de costos x ruta.
costos = {
    "sur": 30000,
    "norte": 50000,
    "oriente": 20000,
    "occidente": 10000
}

"""""-------------------------------------------------------------------------------------"""

# Lista para guardar las reservas.
reservas = []

def registrar_reserva(nombre, ruta, dias):
    if ruta not in costos:
        print("Ruta inválida. Usa: sur, norte, oriente, occidente.")
        return
    
    
    """""-------------------------------------------------------------------------------------"""

    # Calculo del Costo.
    costo_por_dia = costos[ruta]
    costo_total = costo_por_dia * dias

    

    # Validación del Descuento.
    descuento_aplicado = False
    if dias > 20:
        costo_total *= 0.9  # 10% descuento
        descuento_aplicado = True


        """""-------------------------------------------------------------------------------------"""
    


    # Crear reserva.
    reserva = {
        "nombre": nombre,
        "ruta": ruta,
        "dias": dias,
        "costo_total": costo_total,
        "descuento": descuento_aplicado
    }
    
    reservas.append(reserva)
    print(f"Reserva registrada con éxito para {nombre} en la ruta {ruta}.")


    """""-------------------------------------------------------------------------------------"""


