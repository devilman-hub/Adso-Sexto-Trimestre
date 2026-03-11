
#Ejercicio 1: Crear un DataFrame con los nombres y edades de 20 estudiantes.

import pandas as pd 

#Columnas.

nombres = ["Juan", "María", "Pedro Pe", "Luis", "Marío", "Carlos", "Manuel", "Petro", "Clotilde", "Benito",
           "Cristian", "Eugenio", "Ramón", "David", "Jacqueline", "Rigoberta", "Roberto", "Emmanuel", "Jacínto", "Hernesto"]

#Filas.

edades = [20, 35, 27, 24, 22, 28, 33, 30, 25, 45, 41, 30, 22, 39, 20, 54, 28, 46, 32, 50]


df_estudiantes = pd.DataFrame({"nombres": nombres, "edades": edades})


print(df_estudiantes)



#-----------------------------------------------------------------------------------------------------#


#Ejercicio 2: Crear un nuevo df_asistenica con la siguiente información nueva.


import pandas as pd


#DataFrame de Asistencia.

df_asistencia = pd.DataFrame({

    "nombres": df_estudiantes["nombres"],
    "fecha": pd.to_datetime(["2025-05-10"] * 20),
    "asistió": [
        True, False, True, True, False, True, False, True, False, True,
        False, True, False, True, False, True, False, True, False, True
    ],

    "género": ["M", "F", "M", "M", "M", "M", "M", "M", "F", "M",
                "M", "M", "M", "M", "F", "F", "M", "M", "M", "M"]
    
    })

print(df_asistencia)


#Filtrar los Empleados que asistieron.

print("Empleados que asistieron:")
print(df_asistencia[df_asistencia["asistió"] == True]["nombres"])


#-----------------------------------------------------------------------------------------------------#


#Promedio de Edades de los Empleados.

promedio_edades = df_estudiantes["edades"].mean()
print("Promedio de Edades:", promedio_edades)


#-----------------------------------------------------------------------------------------------------#


#Contar quién asistió y quién no.

conteo_asistencia = df_asistencia["asistió"].value_counts()
print("Conteo de Asistencia:")
print(conteo_asistencia)


#-----------------------------------------------------------------------------------------------------#


#Asistencia por género.


asistencia_genero = df_asistencia[df_asistencia["asistió"] == True].groupby("género").size()
print("Asistencia por Género:")
print(asistencia_genero)


#-----------------------------------------------------------------------------------------------------#


#Guardar el Reporte de Asistencia en formato CSV.

df_asistencia.to_csv("reporte_asistencia.csv", index = False)
print("Archivo CSV guardado exitosamente.")