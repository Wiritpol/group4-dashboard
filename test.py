from dash import Dash, dcc, html ,Output,Input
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
df["quantity"] = df["quantity"].replace("-",0)
power = df[df["emission_type"].str.contains("ภาคเกษตร")]
# power2 = power[power["BE"] == 2543]
power3 = df[df["emission_type"].str.contains("ภาคพลังงาน")]

fig = px.line(power, x="BE", y="quantity", color="sub_category")
fig2 = px.bar(power, x="BE", y="quantity", color="sub_category", orientation="v", barmode="group")
# fig3 = px.pie(power, values ="quantity", names ="sub_category")

# fig4 = px.line(power3, x="BE", y="quantity", color="sub_category")
# fig5 = px.bar(power3, x="BE", y="quantity", color="sub_category", orientation="v", barmode="group")
# fig6 = px.pie(power3, values ="quantity", names ="sub_category")

# @app.callback(Output("pie-graph", "figure"), Input("year-slider", "value"))
# def show_data(selected_year):
#     filtered_df = power[power.BE == selected_year]

#     fig = px.pie(
#         filtered_df,
#         values="quantity",
#         names="sub_category",
#         color="sub_category",
#     )
    # fig.update_layout(transition_duration=500)

    # return fig
@app.callback(Output("pie-graph", "figure"), Input("year-slider", "value"))
def show_data(selected_year):
    filtered_df = power[power.BE == selected_year]

    fig = px.bar(filtered_df,x="BE", y="quantity", color="sub_category", orientation="v", barmode="group")
    # fig.update_layout(transition_duration=500)
    return fig
def show_datapie(selected_year):
    filtered_df = power[power.BE == selected_year]

    fig = px.pie(
        filtered_df,
        values="quantity",
        names="sub_category",
        color="sub_category",
    )
    # fig.update_layout(transition_duration=500)

    return fig    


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
                # html.Div(
                #     [dcc.Graph(id="example-graph-3", figure=fig3)], className="row"
                # ),
        
            ],
            className="row",
        ),
        #  html.Div(
        #     children=[
        #         html.Div(
        #             children="ภาคพลังงาน",
        #             style={
        #                 "textAlign": "left",
        #                 "font-size": "28px",
        #                 "color": "white",
        #                 "textAlign": "center"
        #             },
        #         ),
        #     ],
        #     className="row",
        # ),
        # html.Div(
        #     children=[
        #         html.Div(
        #             [dcc.Graph(id="example-graph-1", figure=fig4)], className="row"
        #         ),
        #         html.Div(
        #             [dcc.Graph(id="example-graph-2", figure=fig5)], className="row"
        #         ),
        #         html.Div(
        #             [dcc.Graph(id="example-graph-3", figure=fig6)], className="row"
        #         ),
        
        #     ],
        #     className="row",
        # ),
        # html.Div([
        #     html.Button("Hello", className="btn btn-primary")
            
        # ],className="row",
        # ),
        html.Div(
            [
                html.Div(
                    [
                        dcc.Graph(id="bar-graph"),
                        dcc.Graph(id="pie-graph")
                    ],
                    # className="col-6",
                ),
                html.Div(
                    [
                        dcc.Slider(
                            df["BE"].min(),
                            df["BE"].max(),
                            step=None,
                            value=df["BE"].min(),
                            marks={str(year): str(year) for year in df["BE"].unique()},
                            id="year-slider",
                        ),
                    ],
                    style={"padding-top": "32   px;"},
                ),
            ],
            className="row",
        ),
    ],
    className="container-fluid",
)

if __name__ == "__main__":
    app.run_server(debug=True)
