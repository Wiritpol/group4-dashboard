from dash import Dash, dcc, html, Input, Output
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas

app = Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])
colors = {"background": "#111111", "text": "#7FDBFF"}
df = pandas.read_excel("it-16-30-onet-p6-stats-by-content-by-province.xlsx")
df.columns = [
    "YEAR_COURSE",
    "จังหวัด",
    "ชื่อวิชา",
    "sub_category",
    "en_sub_category",
    "คะแนนเต็ม","คะแนนเฉลี่ย","2","3","4","5","6"
]
df["คะแนนเฉลี่ย"] = df["คะแนนเฉลี่ย"].replace("-", 0)
@app.callback(
    Output("pie-graph", "figure"),
    Output("scatter-graph", "figure"),
    Input("year", "value"),
    Input("จังหวัด", "value"),
)
def show_data(selected_year, emission_type):
    print(selected_year, emission_type)
    filtered_df = df[df["YEAR_COURSE"] == int(selected_year)][
        df["จังหวัด"].str.contains(emission_type)
    ]
    
    fig = px.pie(
        filtered_df,
        values="คะแนนเฉลี่ย",
        names="ชื่อวิชา",
    )
    fig2 = px.scatter(filtered_df, x="คะแนนเฉลี่ย", y="คะแนนเต็ม", color="ชื่อวิชา")

    
    return fig,fig2

app.layout = html.Div(
    children=[
        html.Div(
            children=[
                html.H1(
                    children="คะแนน o-net",
                    style={
                        "textAlign": "center",
                    },
                )
            ],
            className="row",
        ),
        html.Div(
            children=[
                html.Div(
                    children="Dash: A web application framework for your data.",
                    style={
                        "textAlign": "center",
                    },
                ),
            ],
            className="row",
        ),
        html.Div(
            [
                html.Div(
                    [
                        dcc.Graph(id="pie-graph"),
                        dcc.Graph(id="scatter-graph"),
                    ],
                    className="col-8",
        
                ),
                html.Div(
                    [
                        dbc.Select(
                            options=[
                                dict(label=be, value=be) for be in df["YEAR_COURSE"].unique()
                            ],
                            id="year",
                            value=df["YEAR_COURSE"].min(),
                        ),
                        dbc.Select(
                            options=[
                                dict(label=et.strip(), value=et.strip())
                                for et in df["จังหวัด"].unique()
                            ],
                            id="จังหวัด",
                            value=df["จังหวัด"][0],
                        ),
                    ],
                    className="col-4",
                ),
            ],
            className="row",
        ),
    ],
    className="container-fluid",
)

if __name__ == "__main__":
    app.run_server(debug=True)
