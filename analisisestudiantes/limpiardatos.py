import pandas as pa
from unidecode import unidecode 


#Cargar los datos.

dataset = pa.read_csv("notas_estudiantes.csv")
print(dataset)

#Limpiar columna Carrera; espacio en blanco, primera enn mayúscula y quitar las tíldes.

dataset["Carrera"] = dataset["Carrera"].apply(lambda x: unidecode(x.strip().title()) if isinstance(x, str) else x)
print(dataset)

dataset["Nombre"] = dataset["Nombre"].apply(lambda x: unidecode(x.strip().title()) if isinstance(x, str) else x)
print(dataset)

#Eliminar las filas con Nombre, Edad, Carrera y Notas vacías.

dataset = dataset.dropna(subset = ["Nombre", "Edad", "Carrera", "Nota1", "Nota2", "Nota3"])

#Cambiar tipo de Dato Float a Int.
dataset["Edad"] = dataset["Edad"].astype(int)


#Eliminar duplicados.
dataset = dataset.drop_duplicates()
print(dataset)

#Crear función para Calcular el Promedio de la Materia.

dataset["Promedio"] = dataset[["Nota1", "Nota2", "Nota3"]].mean(axis = 1)
dataset["Promedio"] = dataset["Promedio"].round(1)
print(dataset)

#Función para Clasificar el Promedio Excelente, Bueno, Regular.

def clasificarpro(prome):
    if prome >= 4.5:
        return "Excelente"
    elif prome >= 3.5:
        return "Bueno"
    elif prome >= 2.5:
        return "Regular"
    else:
        return "Deficiente"
    
#Llamar a la función y crear columna Desempeño.

dataset["Desempeño"] = dataset["Promedio"].apply(clasificarpro)
print(dataset)

Nuevo = dataset.to_excel("notas_limpio.xlsx", index = False)