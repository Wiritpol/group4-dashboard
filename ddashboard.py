from dash import Dash, dcc, html, Input, Output, State
from dash.dependencies import Input, Output, ALL, State, MATCH, ALLSMALLER
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas 
import numpy as np


app = Dash(__name__, external_stylesheets=[dbc.themes.SKETCHY])
df = pandas.read_excel('it-16-30-onet-p6-stats-by-content-by-province.xlsx')
df.columns = [
            'YEAR_COURSE', 
            'จังหวัด', 
            'ชื่อวิชา', 
            'sub_category', 
            'en_sub_category', 
            'คะแนนเต็ม','คะแนนเฉลี่ย','2','3','4','5','6']

df["คะแนนเต็ม"] = df["คะแนนเต็ม"].replace("-", 0)


@app.callback(
            Output("pie-graph","figure"), 
            Input('year','value'),
            Input("จังหวัด", "value"),
            Input("choice", "value"),
            )
def update_graph(selected_year, จังหวัด, chart_choice):
    filtted_data = df[df['YEAR_COURSE'] == int(selected_year)][
        df["จังหวัด"].str.contains(จังหวัด)
    ]

    
    if chart_choice == 'scatter':
        fig = px.scatter(filtted_data, 
                        x="คะแนนเฉลี่ย", 
                        y="คะแนนเต็ม", 
                        color="ชื่อวิชา", 
                        color_discrete_map={'วิทยาศาสตร์':'#aaaaaa',
                                        'คณิตศาสตร์':'#d2d0bc',
                                        'ภาษาไทย':'#f7e9b5',
                                        'ภาษาอังกฤษ':'#c3a59f',} 
                        )

        return fig

    elif chart_choice == 'pie':
        fig = px.pie(filtted_data,
                    values='คะแนนเฉลี่ย', 
                    names='ชื่อวิชา',
                    #title='Population of American continent',
                    color='ชื่อวิชา',
                    #color_discrete_sequence=px.colors.sequential.RdBu,
                    color_discrete_map={'วิทยาศาสตร์':'#aaaaaa',
                                        'คณิตศาสตร์':'#d2d0bc',
                                        'ภาษาไทย':'#f7e9b5',
                                        'ภาษาอังกฤษ':'#c3a59f',}                     
                    )
        fig.update_traces(textposition = 'inside',
                        textinfo = 'percent+label')
                     
        return fig


    elif chart_choice == "line":
        fig = px.line(filtted_data, 
                    x="YEAR_COURSE", y="คะแนนเต็ม", 
                    color="sub_category",
                    orientation="v", 
                    text_auto=True)    
        return fig

app.layout = html.Div(
    style={'width': '100%', 'display': 'inline-block','padding': 10},
    children=[
        html.Div(
            children=[
                html.H1(
                    children="คะแนนเฉลี่ย O-NET",
                    style={
                        "textAlign" : "center",
                        "background-color": "#f5f5dc",
                        "border": "5px outset #c39797",
                        "color" : "#696969",
                        # "font-family" : "Mali, sans-serif",
                    },
                )
            ],
            className="row",
        ),
        html.Div(
            children=[
                html.Div(
                    children="ระหว่างปี 2561-2564 ทั่วประเทศ",
                    style={
                        "textAlign": "center",
                        "background-color": "#faebd7",
                        "border": "5px outset #cbbeb5",
                        "color" : "#808080",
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
                    ],
                    className="col-8",
                ),
                html.Div(
                    [
                        dbc.Select(
                            id="year",
                            value=df["YEAR_COURSE"].min(),
                            options=[{'label': s, 'value': s} for s in np.sort(df['YEAR_COURSE'].unique())],    
                        ),
                       
                        dbc.Select(
                            id="จังหวัด",
                            value=df["จังหวัด"][0],
                            options=[
                                dict(label=et.strip(), value=et.strip())
                                for et in df["จังหวัด"].unique()
                            ],
                        ),
                        dcc.RadioItems(
                            id=('choice'),
                            options=[{'label': 'Scatter Chart', 'value': 'scatter'},
                                    {'label': 'Pie Chart', 'value': 'pie'}],
                            value= 'scatter', 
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

                        
                        

if __name__ == '__main__':
    app.run_server(debug=True)