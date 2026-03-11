import pandas as pd

#lectura del archivo

df = pd.read_excel("estudiantes.xlsx")
print(df)

#print(df.head)#mostrar las primeras filas
#print(df.info())#mostrar informacion general

#agregar una fila calcule el promedio
df["promedio"] = df[["matematica","ingles","ciencias"]].mean(axis=1)
df["estado"] = df["promedio"].apply(
    lambda x:"accede a la beca" if x >= 4.5 else "No accede a la beca"
)
print(df.isnull().sum())
print(df)
#guardarla en nuevo archivo excel
df.to_excel("analisisresultados.xlsx",index=False)
print("archivo de excel generado")