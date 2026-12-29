import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from app.snapshot import build_market_snapshot

app = Dash(__name__, title="MarketPulse")
colors = {"MSFT": "#1d5ed2", "NVDA": "#00816d", "NASDAQ": "#b14c15"}


def display_date(date):
    year, month, day = date.split("-")
    return f"{day}/{month}/{year}"


def indicator(ticker, data):
    detail = "Indice de référence"
    if ticker != "NASDAQ":
        gap = f"{data['gap']:+.2f}".replace(".", ",")
        detail = f"{gap} points de pourcentage face à l’indice"

    return html.Div(
        [
            html.Strong(f"{data['name']} ({data['symbol']})", style={"color": colors[ticker]}),
            html.Div(
                f"{data['performance']:+.2f} %".replace(".", ","),
                style={"fontSize": 32, "margin": "8px 0"},
            ),
            html.Span(detail, style={"fontSize": 14}),
        ],
        style={
            "borderTop": f"3px solid {colors[ticker]}",
            "padding": "16px 0",
            "flex": "1 1 260px",
        },
    )


def comparison_page(snapshot):
    context = (
        f"{snapshot['source']} · Fréquence {snapshot['frequency']} · "
        f"Du {display_date(snapshot['start_date'])} au {display_date(snapshot['end_date'])} · "
        f"{snapshot['observations']} séances communes"
    )
    return [
        html.P(context, style={"color": "#475d74"}),
        html.P("Données incomplètes · Seules les dates communes sont retenues.")
        if snapshot["dates_filtered"]
        else None,
        html.H2(f"Performances sur {snapshot['period']}"),
        html.Div(
            [indicator(ticker, data) for ticker, data in snapshot["series"].items()],
            style={"display": "flex", "flexWrap": "wrap", "gap": 24},
        ),
        html.Div(
            [
                html.H2("Évolution comparée"),
                dcc.RadioItems(
                    id="metric",
                    options={"base_100": "Base 100", "daily_returns": "Rendements quotidiens"},
                    value="base_100",
                    inline=True,
                    labelStyle={"marginRight": 14},
                ),
            ],
            style={
                "display": "flex",
                "flexWrap": "wrap",
                "justifyContent": "space-between",
                "alignItems": "center",
            },
        ),
        dcc.Graph(
            id="chart", config={"displayModeBar": False}, style={"height": "44vh", "minHeight": 335}
        ),
        html.Small("Clôtures non ajustées des dividendes. Les cours sont chargés au démarrage."),
    ]


def build_figure(series, metric):
    if metric == "base_100":
        field = "value"
        unit = "Base 100"
        suffix = ""
    else:
        field = "return"
        unit = "Rendement quotidien (%)"
        suffix = " %"

    figure = go.Figure()
    for ticker, data in series.items():
        rows = data[metric]
        figure.add_trace(
            go.Scatter(
                name=data["name"],
                x=[row["date"] for row in rows],
                y=[row[field] for row in rows],
                mode="markers" if len(rows) == 1 else "lines",
                line={"color": colors[ticker], "width": 2},
                hovertemplate="%{y:.2f}" + suffix,
            )
        )

    figure.update_layout(
        template="plotly_white",
        hovermode="x unified",
        separators=", ",
        legend={"orientation": "h", "x": 0.5, "xanchor": "center", "y": -0.15},
        margin={"l": 60, "r": 24, "t": 12, "b": 12},
        xaxis={"tickformat": "%m/%y", "hoverformat": "%d/%m/%Y", "showgrid": False},
        yaxis={"title": unit, "ticksuffix": suffix},
    )
    return figure


try:
    snapshot = build_market_snapshot()
except Exception as error:
    content = [
        html.H2("Données indisponibles"),
        html.P(str(error) or type(error).__name__),
        html.P("Vérifiez la connexion à Yahoo Finance, puis relancez le tableau de bord."),
    ]
else:
    if "warning" in snapshot:
        content = [html.H2("Données incomplètes"), html.P(snapshot["warning"])]
    else:
        content = comparison_page(snapshot)

        # Le formulaire et le graphique existent seulement si les données sont valides.
        @app.callback(Output("chart", "figure"), Input("metric", "value"))
        def update_chart(metric):
            return build_figure(snapshot["series"], metric)


app.layout = html.Main(
    [html.H1("MarketPulse"), *content],
    style={
        "maxWidth": 1080,
        "margin": "auto",
        "padding": "8px 4%",
        "fontFamily": "Arial, sans-serif",
        "color": "#172942",
        "overflowWrap": "anywhere",
    },
)


if __name__ == "__main__":
    app.run(debug=False)
