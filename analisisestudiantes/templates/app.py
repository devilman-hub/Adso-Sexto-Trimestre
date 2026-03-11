from flask import Flask, render_template, request, redirect, session, url_for
from database import conectar
from database import obtenerusuarios
from dashprincipal import creartablero


app = Flask(__name__)

@app.route("/", methods = ["GET", "POST"])
def login():

    #Verificar si el Formulario ya fué enviado.

    if request.method == "POST":

        #Capturar los Datos del Formulario.

        username = request.form["username"]
        password = request.form["password"]

        #Verificar si Existe.

        conexion = conectar()
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios WHERE username = %s", (username,))
        usuario = cursor.fetchone()

        if usuario:

            if usuario["password"] == password:
            
                #Creo la sesión del Usuario.
                session["username"] = usuario["username"]
                session["rol"] = usuario["rol"]

                return redirect("/")
            else:
                return "Contraseña Incorrecta"
        else:
            return "Usuario No Encontrado"

    return render_template("login.html")



@app.route("/dashprincipal")
def dashprincipal():
    if "username" not in session:
        return redirect("/")
    
    return f"Bienvenido {session["username"]} al Dash Principal."



if __name__ == "__main__":
    app.run(debug = True) #Correr con tipo Verdadero, para que se mantenga activo.