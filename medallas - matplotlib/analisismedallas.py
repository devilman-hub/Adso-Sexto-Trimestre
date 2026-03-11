import pandas as pd
import plotly.express as px
import os
import dash
from dash import html, Input, Output, dcc



# Cargar Datos.

ruta = os.path.join(os.path.dirname(__file__), 'reporte_final_medallas.xlsx')
df = pd.read_excel(ruta)

# Iniciar App.

app = dash.Dash(__name__)


# Crear Layout.

app.layout = html.Div([

    html.H1("Medallas Olímpicas", style={"textAlign": "center"}),




    # Crear KPI. 
    html.Div([
        html.H2("Total General de Medallas"),
        html.H3(df["Total_medallas"].sum())
    ], style={"textAlign": "center", "marginBottom": "30px"}),




    # Crear Filtros.
    html.Div([
        html.Label("Seleccionar País"),
        dcc.Dropdown(
            options=[{"label": p, "value": p} for p in df["Pais"].unique()],
            id="filtro_pais",
            multi=True,
            placeholder="Filtrar por País"
        ),


        html.Label("Seleccionar Tipo de Gráfico"),
        dcc.Dropdown(
            id="tipo_grafico",
            options=[
                {"label": "Top 10 Países", "value": "top10"}, #Top 10 de Países.
                {"label": "Medallas de Oro", "value": "oro"},
                {"label": "Histograma", "value": "hist"},
                {"label": "Boxplot", "value": "box"},
                {"label": "Distribución Rendimiento", "value": "rend"}
            ],
            value="top10"

        )

    ], style={"width": "40%", "margin": "auto"}),

    dcc.Graph(id="grafico_dinamico"),

    html.H3("Gráfico Circular de Rendimiento", style={"textAlign": "center"}),
    dcc.Graph(
        figure=px.pie(df, names="Nivel_rendimiento", title="Nivel de Rendimiento")
    )


])



#Callback.

#Cuando cambie el tipo de gráfico o el filtro de país → actualiza el gráfico dinámico. 

@app.callback(
    Output("grafico_dinamico", "figure"),
    Input("tipo_grafico", "value"),
    Input("filtro_pais", "value")
)



def actualizar(tipo, paises):

    dff = df.copy()


    if paises:
        dff = dff[dff["Pais"].isin(paises)] #Si el Usuario selecciona Países, sólo muestra países.


    if tipo == "top10":
        top = dff.sort_values("Total_medallas", ascending=False).head(10)
        fig = px.bar(top, x="Pais", y="Total_medallas", title="Top 10 Países")


    elif tipo == "oro":
        fig = px.bar(dff, x="Pais", y="Oro", title="Medallas de Oro")


    elif tipo == "hist":
        fig = px.histogram(dff, x="Total_medallas", title="Histograma de Medallas") #Distribución de Medallas Totales.


    elif tipo == "box":
        fig = px.box(dff, y="Total_medallas", title="Boxplot de Medallas") #Dispersión.


    else:
        fig = px.bar(dff, x="Nivel_rendimiento", title="Distribución de Rendimiento") 



    return fig



# Ejecutar App

if __name__ == "__main__":
    app.run(debug=True)


 