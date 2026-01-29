import json
import dash
from dash import dcc, html, Input, Output
import plotly.express as px

# =====================
# GeoJSON
# =====================
GEOJSON_PATH = "polska-wojewodztwa (1).geojson"
with open(GEOJSON_PATH, encoding="utf-8") as f:
    geojson = json.load(f)

WOJ_FIELD = "name"
locations = [f["properties"][WOJ_FIELD] for f in geojson["features"]]

# =====================
# Mapowanie województw na strony
# =====================
LINKI = {
    "Slaskie": "https://www.slaskie.pl/content/slaskie-zlapiesz-swoj-rytm-turystyka",
    "Malopolskie": "https://visitmalopolska.pl/en_GB",
    "Pomorskie": "https://odkryjpomorze.pl/artykul/pomorskie-atrakcje-turystyczne",
    "Lodzkie": "https://www.lodzkie.pl/turystyka/turystyka-w-lodzkiem/odkrywaj-lodzki/przyrodniczo",
    "Swietokrzyskie": "https://swietokrzyskie.pl/atrakcje-turystyczne-w-wojewodztwie-swietokrzyskim/",
    "Dolnoslaskie": "https://dolnyslask.travel/",
    "Warminsko-Mazurskie": "https://www.polska.travel/warminsko-mazurskie/",
    "Zachodniopomorskie": "https://www.polska.travel/zachodniopomorskie/",
    "Mazowieckie": "https://mazowsze.travel/",
    "Podkarpackie": "https://podkarpackie.travel/podkarpackie--turystyczne-top-10",
    "Lubelskie": "https://www.polska.travel/lubelskie/",
    "Lubuskie": "https://atrakcjelubuskie.pl/",
    "Opolskie": "https://www.visitopolskie.pl/",
    "Podlaskie": "https://visit.podlaskie.eu/turystyka/top-10-w-podlaskiem/",
    "Wielkopolskie": "https://polskapogodzinach.pl/wielkopolska-atrakcje-turystyczne/",
    "Kujawsko-Pomorskie": "https://kujawsko-pomorskie.travel/pl/content/mapa-atrakcji-turystycznych"
}

# =====================
# Bazowe wartości
# =====================
z_values = [1]*len(locations)

# =====================
# Tworzymy mapę – nowa funkcja choropleth_map
# =====================
fig = px.choropleth_map(
    geojson=geojson,
    locations=locations,
    featureidkey=f"properties.{WOJ_FIELD}",
    color=z_values,
    color_continuous_scale=[[0, "#a8e6a3"], [1, "#a8e6a3"]],
    hover_name=locations,
    hover_data={},
    center={"lat": 70.0, "lon": 35.0},
    zoom=80
)


# Konfiguracja hover i linii
fig.update_traces(
    hovertemplate='<b style="font-size:25px;">Województwo %{location}</b><extra></extra>',
    marker_line_color="white",
    marker_line_width=1
)

# Statyczna mapa – brak przesuwania/zoom
fig.update_layout(
    mapbox=dict(
        style="open-street-map",
        center={"lat": 70.0, "lon": 35.0},
        zoom=20,
        pitch=0,
        bearing=0
    ),
    dragmode=False,
    hovermode="closest",
    margin=dict(l=0, r=0, t=0, b=0)
)

# =====================
# Dash App
# =====================
app = dash.Dash(__name__)

app.layout = html.Div(
    style={
        "height": "200vh",
        "width": "200vw",
        "backgroundColor": "#e6ffe6",
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center",
        "padding": "140px"
    },
    children=[
        html.H1(
            "Witaj w turystycznej Polsce!",
            style={"textAlign": "center", "color": "#006400"}
        ),
        html.P(
            "Na tej stronie możesz w szybki sposób sprawdzić, jakie atrakcje turystyczne "
            "czekają na Ciebie w poszczególnych regionach naszego Kraju. Zapraszam ❤️",
            style={"textAlign": "center", "maxWidth": "1000px", "color": "#004d00"}
        ),
        dcc.Graph(
            id="mapa",
            figure=fig,
            style={"width": "80%", "height": "90%"},
            config={"displayModeBar": False}
        )
    ]
)

# =====================
# Callback – kliknięcie w województwo otwiera link w nowej karcie
# =====================
@app.callback(
    Output("mapa", "clickData"),  # dummy output
    Input("mapa", "clickData")
)
def open_link(clickData):
    if clickData:
        woj = clickData["points"][0]["location"]
        if woj in LINKI:
            return dash.no_update, dash.no_update, html.Script(f"window.open('{LINKI[woj]}', '_blank')")
    return dash.no_update

# =====================
# Run
# =====================
server = app.server
if __name__ == "__main__":
    app.run(debug=True)


