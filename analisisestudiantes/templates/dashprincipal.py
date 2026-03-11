import pandas as pd
import plotly.express as px
import os
import dash
from dash import html, Input, Output, dcc
from dash import dash_table
from database import obtenerestudiantes, server
from flask import session


#Ruta para Cargar desde la Base de Datos.

def creartablero(server):

    #Cargar Datos Iniciales.
    dataf = obtenerestudiantes()

    #Iniciar App.
    appnotas = dash.Dash(__name__, server = server, 
                        url_base_pathname="/dashprincipal/",
                        suppress_callback_exceptions=True)


    appnotas.layout = html.Div([

        html.H1(
            "Tablero Avanzado",
            style={
                "textAlign": "center",
                "backgroundColor": "#353968",
                "color": "#333",
                "padding": "20px",
                "fontFamily": "cursive"
            }
        ),

        # Filtros
        html.Div([

            html.Label("Seleccionar Carrera"),

            dcc.Dropdown(
                id="filtro_carrera",
                options=[{"label": ca, "value": ca}
                        for ca in sorted(dataf["Carrera"].unique())],
                value=dataf["Carrera"].unique()[0],
            ),

            html.Br(),

            html.Label("Rango de edad"),

            dcc.RangeSlider(
                id="slider_edad",
                min=dataf["Edad"].min(),
                max=dataf["Edad"].max(),
                step=1,
                value=[dataf["Edad"].min(), dataf["Edad"].max()],
                tooltip={"placement": "bottom", "always_visible": True}
            ),

            html.Br(),

            html.Label("Rango de promedio"),

            dcc.RangeSlider(
                id="slider_promedio",
                min=0,
                max=5,
                step=0.1,
                value=[0, 5],
                tooltip={"placement": "bottom", "always_visible": True}
            ),

        ], style={"width": "80%", "margin": "auto"}),

        html.Br(),

        html.Div(
            id="kips",
            style={
                "display": "flex",
                "justifyContent": "space-around",
                "backgroundColor": "#f0f0f0",
                "padding": "20px",
                "borderRadius": "10px"
            }
        ),

        html.Br(),

        dcc.Loading(
            dash_table.DataTable(
                id="tabla",
                page_size=8,
                filter_action="native",
                sort_action="native",
                row_selectable="multi",
                selected_rows=[],
                style_table={"overflowX": "auto"},
                style_cell={"textAlign": "center", "padding": "5px"}
            ),
            type="circle"
        ),

        html.Br(),

        dcc.Graph(id="gra_detallado"),

        html.Br(),

        dcc.Tabs([
            dcc.Tab(label="Histograma", children=[dcc.Graph(id="histograma")]),
            dcc.Tab(label="Dispersion", children=[dcc.Graph(id="dispersion")]),
            dcc.Tab(label="Desempeño", children=[dcc.Graph(id="Pie")]),
        ])
    ])

    # Callback principal
    @appnotas.callback(
        Output("tabla", "data"),
        Output("tabla", "columns"),
        Output("kips", "children"),
        Output("gra_detallado", "figure"),
        Output("histograma", "figure"),
        Output("dispersion", "figure"),
        Output("Pie", "figure"),
        Input("filtro_carrera", "value"),
        Input("slider_edad", "value"),
        Input("slider_promedio", "value")
    )
    def actualizar_comp(carrera, rangoedad, rangoprome):

        filtro = dataf[
            (dataf["Carrera"] == carrera) &
            (dataf["Edad"] >= rangoedad[0]) &
            (dataf["Edad"] <= rangoedad[1]) &
            (dataf["Promedio"] >= rangoprome[0]) &
            (dataf["Promedio"] <= rangoprome[1])
        ]

        # KPIs
        promedio = round(filtro["Promedio"].mean(), 2)
        total = len(filtro)
        maximo = round(filtro["Promedio"].max(), 2)

        kips = [
            html.Div([html.H4("Promedio"), html.H2(promedio)]),
            html.Div([html.H4("Total estudiantes"), html.H2(total)]),
            html.Div([html.H4("Máximo"), html.H2(maximo)]),
        ]

        # Gráfico detallado (Notas por estudiante)
        fig_detalle = px.bar(
            filtro,
            x="Nombre",
            y=["Nota1", "Nota2", "Nota3"],
            barmode="group",
            title="Notas por Estudiante"
        )

        # Histograma
        fig_hist = px.histogram(
            filtro,
            x="Promedio",
            nbins=10,
            title="Distribución del Promedio"
        )

        # Dispersión
        fig_disp = px.scatter(
            filtro,
            x="Edad",
            y="Promedio",
            color="Carrera",
            title="Edad vs Promedio",
            trendline="ols"
        )

        # Pie desempeño
        fig_pie = px.pie(
            filtro,
            names="Carrera",
            title="Distribución por Carrera"
        )

        return (
            filtro.to_dict("records"),
            [{"name": i, "id": i} for i in filtro.columns],
            kips,
            fig_detalle,
            fig_hist,
            fig_disp,
            fig_pie
        )

    return appnotas