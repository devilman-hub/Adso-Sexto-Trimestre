import pandas as pd
import plotly.express as px
import dash
from dash import html, Input, Output, dcc, dash_table
from database import obtenerestudiantes


def creartablero(server):

    # Crear app Dash
    appnotas = dash.Dash(
        __name__,
        server=server,
        url_base_pathname="/dashprincipal/",
        suppress_callback_exceptions=True
    )

    # Carga inicial solo para valores por defecto del layout
    _init = obtenerestudiantes()

    # Evitar errores si la BD está vacía
    if _init.empty:
        _init = pd.DataFrame(columns=[
            "Id_estudiante",
            "Nombre_estudiante",
            "Edad_estudiante",
            "Carrera_estudiante",
            "Nota1",
            "Nota2",
            "Nota3",
            "Promedio",
            "Desempeño"
        ])

    carreras = _init["Carrera_estudiante"].unique()
    valor_default = carreras[0] if len(carreras) > 0 else None

    edad_min = int(_init["Edad_estudiante"].min()) if not _init.empty else 0
    edad_max = int(_init["Edad_estudiante"].max()) if not _init.empty else 100

    # ===================== Layout =====================
    appnotas.layout = html.Div([

        # Header
        html.Div([
            html.Div([
                html.H3("Dashboard", style={"marginRight": "20px", "color": "white"}),
                html.Span(id="usuario_header", style={"fontWeight": "bold", "color": "white"})
            ], style={"display": "flex", "alignItems": "center", "gap": "15px",}),

            html.Div([
                html.A(
                    "Registrar Estudiante",
                    href="/registro_estudiante",
                    style={
                        "backgroundColor": "#3498db",
                        "color": "white",
                        "padding": "8px 16px",
                        "textDecoration": "none",
                        "borderRadius": "5px",
                        "marginRight": "10px",
                        "fontWeight": "bold"
                    }
                ),
                html.A(
                    "Cerrar Sesión",
                    href="/logout",
                    style={
                        "backgroundColor": "red",
                        "color": "white",
                        "padding": "8px 16px",
                        "textDecoration": "none",
                        "borderRadius": "5px",
                        "fontWeight": "bold"
                    }
                ),
                html.A(
                    "carga masiva",
                    href="/carga_masiva",
                    style={
                        "backgroundColor": "orange",
                        "color": "white",
                        "padding": "8px 16px",
                        "textDecoration": "none",
                        "borderRadius": "5px",
                        "fontWeight": "bold"
                    }
                )
            ])
        ], style={
            "display": "flex",
            "justifyContent": "space-between",
            "alignItems": "center",
            "padding": "15px 30px",
            "backgroundColor": "#1E1BD2"
        }),

        # Título
        html.H1(
            "TABLERO AVANZADO",
            style={
                "textAlign": "center",
                "backgroundColor": "#73AECAFF",
                "color": "white",
                "padding": "20px",
                "borderRadius": "10px"
            }
        ),

        # Filtros
        html.Div([
            html.Label("Seleccionar carrera:", style={"fontWeight": "bold"}),
            dcc.Dropdown(
                id="filtro_carrera",
                options=[{"label": ca, "value": ca} for ca in sorted(carreras)],
                value=valor_default
            ),

            html.Br(),

            html.Label("Rango de edad:", style={"fontWeight": "bold"}),
            dcc.RangeSlider(
                id="slider_edad",
                min=edad_min,
                max=edad_max,
                step=1,
                value=[edad_min, edad_max],
                marks={i: str(i) for i in range(edad_min, edad_max + 1, 5)},
                tooltip={"placement": "bottom", "always_visible": True}
            ),

            html.Br(),

            html.Label("Rango promedio:", style={"fontWeight": "bold"}),
            dcc.RangeSlider(
                id="slider_promedio",
                min=0,
                max=5,
                step=0.5,
                value=[0, 5],
                tooltip={"placement": "bottom", "always_visible": True}
            )

        ], style={"width": "80%", "margin": "auto", "padding": "20px",
                  "border": "1px solid #ccc", "borderRadius": "10px"}),

        html.Br(),

        # KPIs
        html.Div(id="kpis", style={"display": "flex", "justifyContent": "space-around"}),

        html.Br(),

        # Barra de búsqueda
        dcc.Input(
            id="busqueda",
            type="text",
            placeholder="Buscar estudiante...",
            style={"marginBottom": "20px", "marginTop": "10px", "padding": "8px", "width": "300px"}
        ),

        html.Br(),

        # Intervalo de refresco automático
        dcc.Interval(
            id="intervalo",
            interval=10000,
            n_intervals=0
        ),

        # Tabla
        dcc.Loading(
            dash_table.DataTable(
                id="tabla",
                page_size=8,
                filter_action="native",
                sort_action="native",
                row_selectable="multi",
                selected_rows=[],
                style_table={"overflowX": "auto"},
                style_cell={"textAlign": "center", "padding": "10px"},
                style_header={"backgroundColor": "#f2f2f2", "fontWeight": "bold"}
            ),
            type="circle"
        ),

        html.Br(),

        # Gráfico detallado
        dcc.Loading(
            dcc.Graph(id="gra_detallado"),
            type="default"
        ),

        html.Br(),

        # Pestañas con gráficos
        dcc.Tabs([
            dcc.Tab(label="Histograma", children=[dcc.Graph(id="histograma")]),
            dcc.Tab(label="Dispersión", children=[dcc.Graph(id="dispersion")]),
            dcc.Tab(label="Desempeño", children=[dcc.Graph(id="pie")]),
            dcc.Tab(label="Promedio por Carrera", children=[dcc.Graph(id="barras")])
        ])

    ], style={"fontFamily": "Arial"})


    #  Callbacks

    # Callback principal
    @appnotas.callback(
        Output("tabla", "data"),
        Output("tabla", "columns"),
        Output("kpis", "children"),
        Output("histograma", "figure"),
        Output("dispersion", "figure"),
        Output("pie", "figure"),
        Output("barras", "figure"),
        Input("filtro_carrera", "value"),
        Input("slider_edad", "value"),
        Input("slider_promedio", "value"),
        Input("busqueda", "value"),
        Input("intervalo", "n_intervals")  # refresco automático
    )
    def actualizar_comp(carrera, rangoedad, rangoprome, busqueda, n_intervals):

        dataf = obtenerestudiantes()  # datos en  actualización

        filtro = dataf[
            (dataf["Carrera_estudiante"].str.strip() == carrera) &
            (dataf["Edad_estudiante"] >= rangoedad[0]) &
            (dataf["Edad_estudiante"] <= rangoedad[1]) &
            (dataf["Promedio"] >= rangoprome[0]) &
            (dataf["Promedio"] <= rangoprome[1])
        ]

        if busqueda:
            filtro = filtro[
                filtro.apply(lambda row: busqueda.lower() in str(row).lower(), axis=1)
            ]

        promedio = round(filtro["Promedio"].mean(), 2) if not filtro.empty else 0
        total = len(filtro)
        maximo = round(filtro["Promedio"].max(), 2) if not filtro.empty else 0

        kpis = [
            html.Div(
                [html.H4("Promedio"), html.H2(promedio)],
                style={"backgroundColor": "#3498db", "color": "white",
                       "padding": "15px", "borderRadius": "10px"}
            ),
            html.Div(
                [html.H4("Total Estudiantes"), html.H2(total)],
                style={"backgroundColor": "#2ecc71", "color": "white",
                       "padding": "15px", "borderRadius": "10px"}
            ),
            html.Div(
                [html.H4("Nota Máxima"), html.H2(maximo)],
                style={"backgroundColor": "#e67e22", "color": "white",
                       "padding": "15px", "borderRadius": "10px"}
            )
        ]

        histo = px.histogram(filtro, x="Promedio", nbins=10, title="Distribución de Promedios")

        dispersion = px.scatter(
            filtro, x="Edad_estudiante", y="Promedio",
            color="Desempeño", title="Edad vs Promedio"
        )

        pie = px.pie(filtro, names="Desempeño", title="Distribución por Desempeño")

        promedios = dataf.groupby("Carrera_estudiante")["Promedio"].mean().reset_index()
        barras = px.bar(
            promedios, x="Carrera_estudiante", y="Promedio",
            color="Carrera_estudiante", title="Promedio General por Carrera"
        )

        return (
            filtro.to_dict("records"),
            [{"name": i, "id": i} for i in filtro.columns],
            kpis,
            histo,
            dispersion,
            pie,
            barras
        )


    # Callback gráfico detallado
    @appnotas.callback(
        Output("gra_detallado", "figure"),
        Input("tabla", "derived_virtual_data"),
        Input("tabla", "derived_virtual_selected_rows"),
        Input("intervalo", "n_intervals")  # ✅ conectado para refresco automático
    )
    def actualizartab(rows, selected_rows, n_intervals):

        if rows is None:
            return px.scatter(title="Sin datos")

        dff = pd.DataFrame(rows)

        if selected_rows:
            dff = dff.iloc[selected_rows]

        fig = px.scatter(
            dff,
            x="Edad_estudiante",
            y="Promedio",
            color="Desempeño",
            size="Promedio",
            title="Análisis Detallado (Selecciona filas en la tabla)"
        )

        return fig

    return appnotas