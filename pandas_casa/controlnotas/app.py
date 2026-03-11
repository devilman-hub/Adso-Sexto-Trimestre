from flask import Flask, render_template, request, redirect, session
from database import conectar
from database import obtenerusuarios
from dashprincipal import creartablero
from database import insertar_estudiante
import unicodedata
import pandas as pd

app = Flask(__name__)

#Clave necesaria para Iniciar Sesión.

app.secret_key = "40414732"

#Crear Dashboard.
creartablero(app)

#Evitar caché en páginas protegidas.
@app.after_request
def add_header(response):
    response.headers["Cache-Control"] = "no-store, no-cache ,must-revalidate,max-age=0"
    response.headers["Pragma"]= "no-cache"
    response.headers["Expires"]= "0"
    return response

@app.route("/",methods=["GET","POST"])
def login():

    #Verificar si el Formulario fué enviado.
    if request.method == "POST":

        #Capturar los Datos del Formulario.

        username = request.form["username"]
        password = request.form["password"]

        usuario = obtenerusuarios(username)
 
        #Verificar si existe.
        if usuario:

          if usuario["password"] == password:

              #Crear la sesion del usuario.
              session["username"] = usuario["username"]
              session["rol"] = usuario["rol"]

              return redirect("/dashprincipal")
          else:
              return "Contraseña incorrecta"
        else:
             return "Usuario no existe"

    return  render_template("login.html")
              

@app.route("/dashprincipal")
def dashprinci():
    if "username"  not in session:
        return redirect("/")

    return render_template("dashprinci.html", usuario=session["username"])

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
    

@app.route("/registro_estudiante", methods=["GET", "POST"])
def registroestudiante():
    if "username" not in session:
        return redirect("/")
    
    if request.method == "POST":

        nombre = request.form["nombre"]
        edad = request.form["edad"]
        carrera = request.form["carrera"]
        nota1 = float(request.form["nota1"])
        nota2 = float(request.form["nota2"])
        nota3 = float(request.form["nota3"])

        #Calcular el Promedio.

        promedio = round((nota1 + nota2 + nota3)/3,2)

        #Calcular el Desempeño.
        if promedio >= 4.5:
            desempeño = "Excelente"
        elif promedio >= 4:
            desempeño = "Bueno"
        elif promedio >= 3:
            desempeño = "Regular"
        else:
            desempeño = "Bajo"

        #Calcular Desempeño.

        desempeno = calculardesempeño(promedio)

        #Llamar conexión.
         
        insertar_estudiante(nombre, edad, carrera, nota1, nota2, nota3, promedio, desempeno)

        return redirect("/dashprincipal")
    
    return render_template("registro_estudiante.html")


#función para quitar acentos.

def quitar(texto):
    if pd.isna(texto):
        return texto
    

    texto = str(texto)

    return ''.join(

        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
        
        )

#Función para calcular desempeño
def calculardesempeño(promedio):
    if promedio >= 4.5:
        return "Excelente"
    elif promedio >= 4:
        return "Bueno"
    elif promedio >= 3:
        return "Regular"
    else:
        return "Bajo"


#Leer archivo.

archivo = "estudiantes.xlsx"
df = pd.read_excel(archivo)


#Limpiar Nombres.

df["Nombre"] = df["Nombre"].astype(str).str.strip() #Quitar espacio vacíos.
df["Nombre"] = df["Nombre"].apply(quitar) #Llamar la Función de quitar acentos.
df["Nombre"] = df["Nombre"].str.title() #La primera es mayúscula.


#Limpiar.

df["Carrera"] = df["Carrera"].astype(str).str.strip() #Quitar espacio vacíos.
df["Carrera"] = df["Carrera"].apply(quitar) #Llamar la Función de quitar acentos.
df["Carrera"] = df["Carrera"].str.title() #La primera es mayúscula.


#Eliminar Edades Negativas.

df = df[df["Edad"]>= 0]

#Validar las Notas entre 0 y 5.

df = df[(df["Nota1"]>=0) & (df["Nota1"]<=5)&
        (df["Nota2"]>=0) & (df["Nota2"]<=5)&
        (df["Nota3"]>=0) & (df["Nota3"]<=5)
]

#Calcular el Promedio.
            
df["Promedio"] = (df["Nota1"] + df["Nota2"] + df["Nota3"]) / 3
df["Promedio"] = df["Promedio"].round(2)


#Eliminar los Promedios mayores a 5.

df = df[df["Promedio"] <= 5]

#Calcular Desempeño.
            
df["Desempeño"] = df["Promedio"].apply(calculardesempeño)

#Eliminar Duplicados.
            
df = df.drop_duplicates(subset = ["Nombre", "Carrera"])

#Insertar en la Base de Datos.

conn = conectar()
cursor = conn.cursor()

for _, row in df.iterrows():
    
     query = """INSERT INTO estudiantes (Nombre, Edad, Carrera, nota1, nota2, nota3, Promedio, Desempeño) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""

     cursor.execute(query,(
         row["Nombre"],
         row["Edad"],
         row["Carrera"],
         row["Nota1"],
         row["Nota2"],
         row["Nota3"],
         row["Promedio"],
         row["Desempeño"]
     ))

conn.commit()
conn.close()

print(f"Carga Exitosa. Se insertaron {len(df)} Estudiantes.")


if __name__ == "__main__":
    app.run(debug=True)