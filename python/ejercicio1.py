import pandas as pd

#lectura del Archivo.

df = pd.read_excel("estudiantes.xlsx")
print(df)

#dataframe = tablas y columnas.

#print(df.head) #Mostrar las primeras filas del dataframe

#print(df.info()) #Mostrar la información general.


#agregar una fila que calcule el promedio.
df["promedio"] = df[["matematica", "ingles", "ciencias"]].mean(axis=1)
df["estado"] = df["promedio"].apply(
    lambda x: "Accede a la Beca" if x >= 4.5 else "No accede a la Beca."
)
print(df.isnull().sum())
print(df)

#Guardarla en nuevo archivo Excel / Generar un nuevo archivo.
df.to_excel("analisisresultados.xlsx", index = False)
print("Archivo guardado exitosamente.")