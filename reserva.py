
# Lista para almacenar usuarios
usuarios = []

# Función para registrar un usuario
def registrar_usuario(nombre, edad):
    # Validaciones
    if not nombre.isalpha():
        print("El nombre solo debe contener letras.")
        return
    if not isinstance(edad, int) or edad <= 0:
        print("La edad debe ser un número positivo.")
        return
    
    # Condición: verificar si ya existe
    if nombre in [u["nombre"] for u in usuarios]:
        print("Ese usuario ya está registrado.")
    else:
        usuarios.append({"nombre": nombre, "edad": edad})
        print(f"Usuario {nombre} registrado con éxito.")

# Función para mostrar usuarios
def mostrar_usuarios():
    if len(usuarios) == 0:
        print("No hay usuarios registrados.")
    else:
        print("Lista de usuarios:")
        for u in usuarios:
            print(f"- {u['nombre']} ({u['edad']} años)")

# Contador de mayores de edad
def contar_mayores():
    contador = 0
    for u in usuarios:
        if u["edad"] >= 18:
            contador += 1
    print(f"Hay {contador} usuarios mayores de edad.")

# Programa principal
while True:
    print("\n--- Menú ---")
    print("1. Registrar usuario")
    print("2. Mostrar usuarios")
    print("3. Contar mayores de edad")
    print("4. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        nombre = input("Nombre: ")
        edad_str = input("Edad: ")
        if edad_str.isdigit():
            edad = int(edad_str)
            registrar_usuario(nombre, edad)
        else:
            print("Edad inválida.")
    elif opcion == "2":
        mostrar_usuarios()
    elif opcion == "3":
        contar_mayores()
    elif opcion == "4":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida.")


