import mysql.connector
import pandas as pd

def conectar():
    conexion = mysql.connector.connect(
        host="localhost",
        user = "root",
        password = "",
        database = "notas2026"
    )
    return conexion

#obtener usuarios
def  obtenerusuarios(username):
     #conectar a la base bd
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        #buscar el usuario en la bd
        cursor.execute("SELECT * FROM usuarios WHERE username=%s",(username,))
        usuario = cursor.fetchone()
        conn.close()
        return usuario

#obtener los estudiantes
def  obtenerestudiantes():
     conn = conectar()
     query = "SELECT * FROM estudiantes"
     df = pd.read_sql(query,conn)
     conn.close()

     return df


#registrar estudiante.

def insertar_estudiante(nombre, edad, carrera, nota1, nota2, nota3, promedio, desempeno):
     conn = conectar()
     cursor = coon.cursor()

     query = """INSERT INTO estudiantes (Nombre, Edad, Carrera, Nota1, Nota2, Nota3, Promedio, Desempeno) values (%s, %s, %s, %s, %s, %s, %s, %s)"""
     cursor.execute(query,(nombre, edad, carrera, nota1, nota2, nota3, promedio, desempeno))
     coon.commit()
     conn.close()

if __name__ == "__main__":
    coon = conectar()
    print("Conexion exitosa")
    coon.close()