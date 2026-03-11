import mysql.connector
import pandas as pd
from templates import app



def conectar():
    conexion = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "",
        database = "colegio"
 
    )



    #Obtener Usuarios.

    def obtenerusuarios(username):
        #Conectar con la Base de Datos.

        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        #Buscar el Usuario en la BD.
        cursor.execute("SELECT * FROM usuarios WHERE username = %s", (username,))
        usuario = cursor.fetchone()
        conn.close()


        #Obtener los Estudiantes.
    def obtenerestudiantes():
        conn = conectar()
        query = "SELECT * FROM estudiantes" 
        df = pd.read_sql(query, conn)
        conn.close()

        return df

    
    return conexion

if __name__ == "__main__":
    app.run(debug = True) #Correr con tipo Verdadero, para que se mantenga activo.
    coon = conectar()
    print("Conexión exitosa")
    coon.close()
