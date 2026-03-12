import dash
from dash import html

app = dash.Dash(__name__)
server = app.server

app.layout = html.Div([
    html.Iframe(
        src="/assets/dashboard.html",
        style={
            "width":   "100%",
            "height":  "100vh",
            "border":  "none",
            "display": "block",
        }
    )
])

if __name__ == "__main__":
    app.run(debug=False)