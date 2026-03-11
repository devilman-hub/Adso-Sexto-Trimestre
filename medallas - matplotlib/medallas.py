import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table
from reportlab.lib.styles import getSampleStyleSheet


#--------------------------------- CARGAR DATOS -----------------------------------------

df = pd.read_csv("medallas.csv")

#--------------------------------- PRIMERAS 5 FILAS -----------------------------------------

print("\nPrimeras 5 Filas:")
print(df.head())

#--------------------------------- INFORMACIÓN PRINCIPAL -----------------------------------------

print("\nInformación Principal del DataFrame:")
df.info()

#--------------------------------- ESTADÍSTICAS DESCRIPTIVAS -----------------------------------------

print("\nEstadísticas Descriptivas:")
print(df.describe())

#--------------------------------- REGISTROS -----------------------------------------

print("\nCantidad de Registros:", df.shape[0])
print("\nCantidad de Columnas:", df.shape[1])

#--------------------------------- VALORES NULOS -----------------------------------------

print("\nValores Nulos:")
print(df.isnull().sum())

#-------------------------------- ELIMINAR DATOS DUPLICADOS -----------------------------------------

df = df.drop_duplicates()

df = df.fillna(0)

#-------------------------------- REEMPLAZAR NULOS -----------------------------------------


df["Oro"] = df["Oro"].fillna(0)

df["Plata"] = df["Plata"].fillna(0)

df["Bronce"] = df["Bronce"].fillna(0)


#Columna Total.

df["Total_medallas"] = df["Oro"] + df["Plata"] + df["Bronce"]


#--------------------------------- ANÁLISIS ESTADÍSTICO -----------------------------------------

total_por_pais = df.groupby("Pais")["Total_medallas"].sum()

print("\nTotal de Medallas por País:")
print(total_por_pais)

#País con más Oro.

pais_mas_oro = df.loc[df["Oro"].idxmax(), "Pais"]
print("\nPaís con más Medallas de Oro:", pais_mas_oro)

#País con más Total.

pais_mas_total = df.loc[df["Total_medallas"].idxmax(), "Pais"]
print("\nPaís con más Medallas:", pais_mas_total)

#Estadísticas de las medallas totales.

print("\nPROMEDIO DE MEDALLAS:", df["Total_medallas"].mean())
print("MEDIANA:", df["Total_medallas"].median())
print("DESVIACIÓN ESTÁNDAR:", df["Total_medallas"].std())

#--------------------------------- PROBABILIDAD -----------------------------------------

prob_10 = (df["Total_medallas"] > 10).mean()
prob_oro = (df["Oro"] > 5).mean() 
prob_1 = (df["Total_medallas"] >= 1).mean()

print("\nProbabilidad > 10 Medallas:", prob_10)
print("\nProbabilidad > 5 Medallas de Oro:", prob_oro)
print("\nProbabilidad > 1 Medallas:", prob_1)

#--------------------------------- RANKING Y AGRUPACIONES -----------------------------------------

ranking = df.sort_values("Total_medallas", ascending=False)

print("\nTOP 5 TOTAL MEDALLAS:")
print(ranking.head(5))

print("\nTOP 5 MEDALLAS DE ORO:")
print(df.sort_values("Oro", ascending = False).head(5))

print("\nPAÍS CON MENOS MEDALLAS:")
print(df.loc[df["Total_medallas"].idxmin(), "Pais"])


#--------------------------------- VISUALIZACIÓN -----------------------------------------

#Gráfico 1: Top 10 Países por Medallas.

ranking.head(10).plot(kind="bar", x="Pais", y="Total_medallas")
plt.title("TOP 10 Países por Medallas")
plt.show()

#Gráfico 2: Medallas de Oro por País.

df.plot(kind="bar", x="Pais", y="Oro")
plt.title("Medallas de Oro por País")
plt.show()

#Histograma: Distribución de Medallas.

df["Total_medallas"].plot(kind="hist", bins=10)
plt.title("Distribución de Medallas")
plt.show()

#Boxplot: Boxplot de Medallas.

df["Total_medallas"].plot(kind="box")
plt.title("Boxplot de Medallas")
plt.show()

#--------------------------------- COLUMNA DE RENDIMIENTO -----------------------------------------

def clasificar(total):
    if total > 20:
        return "Alto"
    elif total >= 10:
        return "Medio"
    else:
        return "Bajo"
    
df["Nivel_rendimiento"] = df["Total_medallas"].apply(clasificar)

print("\nCANTIDAD DE PAÍSES POR NIVEL DE RENDIMIENTO:")
print(df["Nivel_rendimiento"].value_counts())

#--------------------------------- CREAR ARCHIVO EXCEL -----------------------------------------

reporte_excel = df[[
    "Pais",
    "Oro",
    "Plata",
    "Bronce",
    "Total_medallas",
    "Nivel_rendimiento"
]]

reporte_excel.to_excel("reporte_final_medallas.xlsx", index=False)

print("\n¡Excel Generado Correctamente!")

#--------------------------------- GUARDAR GRÁFICOS -----------------------------------------


#Gráfico 1: Top 10 Países por Medallas.

top10 = df.sort_values("Total_medallas", ascending=False).head(10)
top10.plot(kind="bar", x="Pais", y="Total_medallas")
plt.title("TOP 10 Países por Medallas")
plt.tight_layout()
plt.savefig("grafico_top10.png")
plt.close()

#Gráfico 2: Medallas de Oro por País.

df.sort_values("Oro", ascending=False).plot(kind="bar", x="Pais", y="Oro")
plt.title("Medallas de Oro por País")
plt.tight_layout()
plt.savefig("grafico_oro.png")
plt.close()

#Gráfico 3: Historigrama.

df["Total_medallas"].plot(kind="hist", bins=10)
plt.title("Distribución de Medallas")
plt.tight_layout()
plt.savefig("historigrama.png")
plt.close()

#Gráfico 4: Boxplot de Medallas.

df["Total_medallas"].plot(kind="box")
plt.title("Boxplot de Medallas")
plt.tight_layout()
plt.savefig("boxplot.png")
plt.close()

#--------------------------------- CREAR PDF -----------------------------------------

doc = SimpleDocTemplate("reporte_final_medallas.pdf")
styles = getSampleStyleSheet()

elementos = []

#TÍTULO.

elementos.append(Paragraph("REPORTE ANÁLISIS DE MEDALLAS", styles["Title"]))
elementos.append(Spacer(1, 20))

#TABLA RESUMEN.

tabla_resumen = [
    ["Indicador", "Valor"],
    ["Total Países", str(df.shape[0])],
    ["País con Más Oro", df.loc[df["Oro"].idxmax(), "Pais"]],
    ["País con Más Medallas", df.loc[df["Total_medallas"].idxmax(), "Pais"]],
    ["Promedio Medallas", str(round(df["Total_medallas"].mean(), 2))]
]

elementos.append(Table(tabla_resumen))
elementos.append(Spacer(1, 20))

#GRÁFICOS.

imagenes = ["grafico_top10.png", "grafico_oro.png", "historigrama.png", "boxplot.png"]

for img in imagenes:
    elementos.append(Image(img, width=400, height=300))
    elementos.append(Spacer(1, 15))


conclusion = """El análisis de medallas permite identificar claramente qué países dominan el desempeño deportivo.
Se observa una alta cantidad de medallas en un pequeño grupo de países líderes.
La mayoría de naciones se ubican en niveles de rendimiento bajos o medios.
Existe una relación directa entre la cantidad de medallas de oro y el total obtenido.
Este tipo de análisis es útil para evaluar competitividad deportiva y tendencias globales. """

elementos.append(Paragraph(conclusion, styles["BodyText"]))

#CREAR PDF.
doc.build(elementos)

print("PDF generado exitosamente.")