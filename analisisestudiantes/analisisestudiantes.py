import pandas as pd
import plotly.express as px
import os
import dash
from dash import html, Input, Output, dcc


#---------------------------------------------------------------------------------------------------------------------------------------------------
# Cargar datos


ruta = os.path.join(os.path.dirname(__file__), 'notas_limpio.xlsx')
dataf = pd.read_excel(ruta)


#---------------------------------------------------------------------------------------------------------------------------------------------------
# Crear columna Desempeño si no existe.
dataf["Desempeño"] = pd.cut(
    dataf["Promedio"],
    bins=[0, 70, 85, 100],
    labels=["Bajo", "Medio", "Alto"]
)

#---------------------------------------------------------------------------------------------------------------------------------------------------
# Iniciar App.

appnotas = dash.Dash(__name__)

#---------------------------------------------------------------------------------------------------------------------------------------------------
# Crear el Layout.

appnotas.layout = html.Div([

    html.H1("Tablero de Notas de Estudiantes",
            style={
                "textAlign": "center",
                "color": "#000000",
                "padding": "20px",
                "fontFamily": "cursive",
                "backgroundColor": "#ad98fa"
            }),

    html.Label("Seleccionar Carrera:", style={"margin": "10px"}),

    dcc.Dropdown(
        id="filtro_materia",
        options=[{"label": c, "value": c}
                 for c in sorted(dataf["Carrera"].unique())],
        value=dataf["Carrera"].unique()[0],
        style={"width": "300px", "margin": "auto"}
    ),

    html.Br(),

#---------------------------------------------------------------------------------------------------------------------------------------------------

#Crear los Tabs de los Gráficos. 

    dcc.Tabs([

        dcc.Tab(label="Histograma",
                children=[dcc.Graph(id="historigram")]),

        dcc.Tab(label="Edad Vs. Promedios",
                children=[dcc.Graph(id="dispersion")]),

        dcc.Tab(label="Desempeño",
                children=[dcc.Graph(id="pie")]),

        dcc.Tab(label="Promedio por Carrera",
                children=[dcc.Graph(id="barras")]),

    ])

])

#---------------------------------------------------------------------------------------------------------------------------------------------------
# Callback.

@appnotas.callback(
    Output("historigram", "figure"),
    Output("dispersion", "figure"),
    Output("pie", "figure"),
    Output("barras", "figure"),
    Input("filtro_materia", "value")

)



def actualizarG(filtro_materia):

    filtro = dataf[dataf["Carrera"] == filtro_materia]
#---------------------------------------------------------------------------------------------------------------------------------------------------
# HISTOGRAMA -----> Crear los Gráficos. 
    histo = px.histogram(
        filtro,
        x="Promedio",
        nbins=10,
        title=f"Distribución de Promedios - {filtro_materia}",
        color_discrete_sequence=["#9be011"]
    )


    histo.update_layout(
        template="plotly_white",
        yaxis_title="Cantidad de Estudiantes"
    )

#---------------------------------------------------------------------------------------------------------------------------------------------------
# DISPERSIÓN -----> Crear los Gráficos. 
    disper = px.scatter(
        filtro,
        x="Edad",
        y="Promedio",
        color="Desempeño",
        title=f"Edad vs Promedio - {filtro_materia}",
        color_discrete_sequence=px.colors.qualitative.Set2
    )


    disper.update_layout(template="plotly_white")

#---------------------------------------------------------------------------------------------------------------------------------------------------
# PIE -----> Crear los Gráficos. 
    pie = px.pie(
        filtro,
        names="Desempeño",
        title=f"Desempeño - {filtro_materia}"
    )

#---------------------------------------------------------------------------------------------------------------------------------------------------
# BARRAS -----> Crear los Gráficos.  

    promedios = filtro.groupby("Carrera")["Promedio"].mean().reset_index()


    barras = px.bar(
        promedios,
        x="Carrera",
        y="Promedio",
        title="Promedio de Notas por Carrera",
        color="Carrera",
        color_discrete_sequence=px.colors.qualitative.Set3
    )


    barras.update_layout(template="plotly_white")



    return histo, disper, pie, barras

#---------------------------------------------------------------------------------------------------------------------------------------------------
# Ejecutar App
#---------------------------------------------------------------------------------------------------------------------------------------------------


if __name__ == '__main__':

    appnotas.run(debug=True)