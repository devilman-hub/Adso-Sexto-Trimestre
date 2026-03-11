from flask import Flask, render_template, request, redirect, session
from database import conectar, obtenerusuarios, insertar_estudiante
from dashprincipal import creartablero
import pandas as pd
import unicodedata

app = Flask(__name__)

# Clave necesaria
app.secret_key = "secretico"

creartablero(app)


# Evitar cache en páginas protegidas
@app.after_request
def add_header(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


# Proteger rutas del dashboard
@app.before_request
def proteger_rutas():
    rutas_protegidas = ["/dashprincipal"]
    if any(request.path.startswith(ruta) for ruta in rutas_protegidas):
        if "username" not in session:
            return redirect("/")


# Inicio de sesión
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        usuario = obtenerusuarios(username)

        if not usuario:
            return "Usuario no encontrado"

        if password != usuario["Password"]:
            return "Contraseña incorrecta"

        session["username"] = usuario["Username"]
        session["rol"] = usuario["Rolusuario"]

        return redirect("/dashprincipal")

    return render_template("login.html")


# Cerrar sesión
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# Registro de estudiante
@app.route("/registro_estudiante", methods=["GET", "POST"])
def registroestudiante():
    if "username" not in session:
        return redirect("/")

    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = int(request.form["edad"])
        carrera = request.form["carrera"]
        nota1 = float(request.form["nota1"])
        nota2 = float(request.form["nota2"])
        nota3 = float(request.form["nota3"])

        # Calcular promedio
        promedio = round((nota1 + nota2 + nota3) / 3, 2)

        # Calcular desempeño
        desempeno = clasificar_desempeno(promedio)

        insertar_estudiante(nombre, edad, carrera, nota1, nota2, nota3, promedio, desempeno)

        return redirect("/dashprincipal")

    return render_template("registro_estudiante.html")


# Función para quitar acentos
def quitar_acentos(texto):
    if pd.isna(texto):
        return texto

    texto = str(texto)

    return ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )


# Función para clasificar el desempeño
def clasificar_desempeno(promedio):
    if promedio >= 4.5:
        return "Excelente"
    elif promedio >= 4.0:
        return "Bueno"
    elif promedio >= 3.0:
        return "Regular"
    else:
        return "Bajo"


@app.route("/carga_masiva", methods=["GET","POST"])
def carga_masiva():

    if request.method == "POST":

        archivo = request.files["archivo"]

        # leer archivo
        df = pd.read_excel(archivo)

        # limpiar nombres
        df["Nombre"] = df["Nombre"].astype(str).str.strip()
        df["Nombre"] = df["Nombre"].apply(quitar_acentos)
        df["Nombre"] = df["Nombre"].str.title()

        # limpiar carrera
        df["Carrera"] = df["Carrera"].astype(str).str.strip()
        df["Carrera"] = df["Carrera"].apply(quitar_acentos)
        df["Carrera"] = df["Carrera"].str.title()

        # eliminar edades negativas
        df = df[df["Edad"] >= 0]

        # validar notas entre 0 y 5
        df = df[
            (df["Nota1"] >= 0) & (df["Nota1"] <= 5) &
            (df["Nota2"] >= 0) & (df["Nota2"] <= 5) &
            (df["Nota3"] >= 0) & (df["Nota3"] <= 5)
        ]

        # calcular promedio
        df["Promedio"] = (df["Nota1"] + df["Nota2"] + df["Nota3"]) / 3
        df["Promedio"] = df["Promedio"].round(2)

        # eliminar promedios mayores a 5
        df = df[df["Promedio"] <= 5]

        # calcular desempeño
        df["Desempeño"] = df["Promedio"].apply(clasificar_desempeno)

        # eliminar duplicados
        df = df.drop_duplicates(subset=["Nombre", "Carrera"])

        # insertar en la base de datos
        coon = conectar()
        cursor = coon.cursor()

        for _, row in df.iterrows():
            query = """
            INSERT INTO estudiantes
            (Nombre_estudiante, Edad_estudiante, Carrera_estudiante, Nota1, Nota2, Nota3, Promedio, Desempeño)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (
                row["Nombre"],
                row["Edad"],
                row["Carrera"],
                row["Nota1"],
                row["Nota2"],
                row["Nota3"],
                row["Promedio"],
                row["Desempeño"]
            ))

        coon.commit()
        coon.close()

        return f"Cargue exitoso mi pezz Se insertaron {len(df)} estudiantes"

    return render_template("carga_masiva.html")

if __name__ == "__main__":
    try:
        conexion = conectar()
        print("todo funciona le peluche mi pez")
        conexion.close()
    except Exception as e:
        print("Error al conectar:", e)

    print("corriendo en http://127.0.0.1:5000/")
    app.run(debug=True)