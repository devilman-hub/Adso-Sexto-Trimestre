from flask import Flask, render_template, request, redirect, session
from database import obtenerusuarios
from dashprincipal import creartablero

app =Flask (__name__)

 
app.secret_key ="1234567890"
creartablero(app)
@app.route("/",methods=["GET","POST"])
def login():
 
   
    #Verificar si el formulario fue enviado
    if request.method=="POST":
 
        username = request.form["username"]
        password = request.form["password"]
 
        usuario = obtenerusuarios(username)
 
   
        #Verificar si existe
 
        if usuario:
            if usuario["password"] == password:
 
                #Crear la sesion del usuario.
                session ["username"]=usuario["username"]
                session ["rol"]=usuario["rol"]
                return redirect("/dashprincipal/")
            else :
                return "Contraseña Incorrecta"
        else:
            return "Usuario no Existe"
 
 
    return render_template("login.html")
 
 
@app.route("/dashprincipal")
def dashprinci():
    if ("username") not in session:
        return redirect ("/")
   
    return render_template("dashprinci.html",usuario = session["username"])
 
if __name__=="__main__":
    app.run(debug=True)
 