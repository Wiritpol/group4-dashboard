from dash import Dash, dcc, html
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas

app = Dash(__name__, external_stylesheets=[dbc.themes.DARKLY])

colors = {"background": "#000000", "text": "#7FDBFF"}

# assume you have a "long-form" data frame
# see https://plotly.com/python/px-arguments/ for more options
df = pandas.read_excel("ghg-emission-of-thailand-edited-july-2021.xlsx")
df.columns = [
    "BE",
    "emission_type",
    "category",
    "sub_category",
    "en_sub_category",
    "quantity",
]
power = df[df["emission_type"].str.contains("ภาคเกษตร")]
# power2 = power[power["BE"] == 2543]
power3 = df[df["emission_type"].str.contains("ภาคพลังงาน")]
power_industrial = df[df["emission_type"].str.contains("ภาคอุตสาหกรรมและการใช้ผลิตภัณฑ์")]
power_forrest = df[df["emission_type"].str.contains("ภาคป่าไม้และการใช้ประโยชน์ที่ดิน")]
power_waste = df[df["emission_type"].str.contains("ภาคของเสีย")]


fig = px.line(power, x="BE", y="quantity", color="sub_category")
fig2 = px.bar(power, x="BE", y="quantity", color="sub_category", orientation="v", barmode="group")
fig3 = px.pie(power, values ="quantity", names ="sub_category")

fig4 = px.line(power3, x="BE", y="quantity", color="sub_category")
fig5 = px.bar(power3, x="BE", y="quantity", color="sub_category", orientation="v", barmode="group")
fig6 = px.pie(power3, values ="quantity", names ="sub_category")

fig7 = px.line(power_industrial, x="BE", y="quantity", color="sub_category")
fig8 = px.bar(power_industrial, x="BE", y="quantity", color="sub_category", orientation="v", barmode="group")
fig9 = px.pie(power_industrial, values ="quantity", names ="sub_category")

fig10 = px.line(power_forrest, x="BE", y="quantity", color="sub_category")
fig11 = px.bar(power_forrest, x="BE", y="quantity", color="sub_category", orientation="v", barmode="group")
fig12 = px.pie(power_forrest, values ="quantity", names ="sub_category")

fig13 = px.line(power_waste, x="BE", y="quantity", color="sub_category")
fig14 = px.bar(power_waste, x="BE", y="quantity", color="sub_category", orientation="v", barmode="group")
fig15 = px.pie(power_waste, values ="quantity", names ="sub_category")



app.layout = html.Div(
    children=[
        html.Div(
            children=[
                html.H1(
                    children="การปล่อยและกักเก็บก๊าซเรือนกระจกของประเทศไทย",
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
                    children="ข้อมูลและสถิติการปล่อยและกักเก็บก๊าซเรือนกระจกของประเทศไทยในแต่ละภาคส่วน",
                    style={
                        "textAlign": "center",
                    },
                ),
            ],
            className="row",
        ),
        html.Div(
            children=[
                html.Div(
                    children="ภาคการเกษตร",
                    style={
                        "textAlign": "left",
                        "font-size": "28px",
                        "color": "white",
                        "textAlign": "center",
                        "background-color": "red"
                    },
                ),
            ],
            className="row",
        ),
        html.Div(
            children=[
                html.Div(
                    [dcc.Graph(id="example-graph-1", figure=fig)], className="col"
                ),
                html.Div(
                    [dcc.Graph(id="example-graph-2", figure=fig2)], className="col"
                ),
                html.Div(
                    [dcc.Graph(id="example-graph-3", figure=fig3)], className="row"
                ),
        
            ],
            className="row",
        ),
         html.Div(
            children=[
                html.Div(
                    children="ภาคพลังงาน",
                    style={
                        "textAlign": "left",
                        "font-size": "28px",
                        "color": "white",
                        "textAlign": "center"
                    },
                ),
            ],
            className="row",
        ),
        html.Div(
            children=[
                html.Div(
                    [dcc.Graph(id="example-graph-1", figure=fig4)], className="row"
                ),
                html.Div(
                    [dcc.Graph(id="example-graph-2", figure=fig5)], className="row"
                ),
                html.Div(
                    [dcc.Graph(id="example-graph-3", figure=fig6)], className="row"
                ),
        
            ],
            className="row",
        ),
        html.Div([
            html.Button("Hello", className="btn btn-primary",)

        ],className="row",
        ),
    ]
)

if __name__ == "__main__":
    app.run_server(debug=True)
