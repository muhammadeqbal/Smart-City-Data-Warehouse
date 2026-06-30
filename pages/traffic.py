import streamlit as st
import pandas as pd
import altair as alt
import plotly.express as px
from config.database import engine
import plotly.express as px

st.set_page_config(layout="wide")

st.title("📊 traffic Dashboard")

# ================= FILTERS =================
# st.sidebar.header("🎛 Filters")

# cities = pd.read_sql("SELECT DISTINCT city FROM dim_location", engine)

# city = st.sidebar.selectbox("City", cities["city"])
# districts = pd.read_sql(f"""SELECT DISTINCT district FROM dim_location WHERE city= '{city}'""", engine)
# district = st.sidebar.selectbox("District", districts["district"])

# year = st.sidebar.selectbox("Year", [2024, 2025, 2026])
# month = st.sidebar.slider("Month", 1, 12, 1)

# # ================= DATA =================
# df = pd.read_sql(f"""
# SELECT 
#     dl.city,
#     dl.district,
#     dt.month,
#     COUNT(*) as traffic_volume
# FROM fact_traffic ft
# JOIN dim_location dl ON ft.location_key = dl.location_key
# JOIN dim_time dt ON ft.time_key = dt.time_key
# WHERE dl.city = '{city}'
# AND dl.district = '{district}'
# AND dt.year = {year}
# AND dt.month = {month}
# GROUP BY dl.city, dl.district, dt.month
# """, engine)

# # ================= KPI =================
# col1, col2, col3 = st.columns(3)

# col1.metric("🚗 Traffic", df["traffic_volume"].sum())
# col2.metric("📍 City", city)
# col3.metric("🏙 District", district)

# # ================= CHART =================
# fig = px.bar(df, x="month", y="traffic_volume", color="district")
# st.plotly_chart(fig, use_container_width=True)


cities = pd.read_sql(
    "SELECT DISTINCT city FROM dim_location ORDER BY city",
    engine
)
st.sidebar.header("🎛 Filters")

city = st.sidebar.selectbox("City", ["All"] + cities["city"].tolist())


if city!="All":
    areas = pd.read_sql(
        f"""SELECT DISTINCT area FROM dim_location WHERE city='{city}' ORDER BY area""",
        engine
    )
    area = st.sidebar.selectbox(
        "Area",
        ["All"] + areas["area"].tolist()
    )
    if area!="All":
        districts = pd.read_sql(
            f"""SELECT DISTINCT district FROM dim_location  WHERE city = '{city}' AND area='{area}' ORDER BY district """,
            engine
        )
        district = st.sidebar.selectbox(
            "District",
            ["All"] + districts["district"].tolist()
        )
        
        if district!="All":
            streets = pd.read_sql(
                f"""SELECT DISTINCT street FROM dim_location  WHERE city='{city}' AND area='{area}' AND district='{district}' ORDER BY street""",
                engine
            )
            street = st.sidebar.selectbox(
                "Street",
                ["All"] + streets["street"].tolist()
            )
            if street!="All":
                streets = pd.read_sql(
                    f"""SELECT DISTINCT street FROM dim_location  WHERE city='{city}' AND area='{area}' AND district='{district}' AND street='{street}' ORDER BY street""",
                    engine
                    )
                street = st.sidebar.selectbox(
                    "Street",
                    ["All"] + streets["street"].tolist()
                )    
            
    # area = st.sidebar.selectbox(
    #     "Area",
    #     ["All"] + areas["area"].tolist()
    # )
    
    

years = pd.read_sql(
    "SELECT DISTINCT year FROM dim_time ORDER BY year",
    engine
)

year = st.sidebar.selectbox(
    "Year",
    ["All"] + years["year"].astype(str).tolist()
)

if year!="All":
    months = pd.read_sql(
        "SELECT DISTINCT month FROM dim_time ORDER BY month",
        engine
    )
    month = st.sidebar.selectbox(
        "Month",
        ["All"] + months["month"].astype(str).tolist()
    )
    if month!="All":
        days = pd.read_sql(
            "SELECT DISTINCT day FROM dim_time ORDER BY day",
            engine
        )

        hours = pd.read_sql(
            "SELECT DISTINCT hour FROM dim_time ORDER BY hour",
            engine
        )

        day = st.sidebar.selectbox(
            "Day",
            ["All"] + days["day"].astype(str).tolist()
        )

        hour = st.sidebar.selectbox(
            "Hour",
            ["All"] + hours["hour"].astype(str).tolist()
        )
    
    
events = pd.read_sql(
    "SELECT DISTINCT event_type FROM dim_event ORDER BY event_type",
    engine
)









event = st.sidebar.selectbox(
    "Event",
    ["All"] + events["event_type"].tolist()
)

if year=="All" and city=="All":
    query="""
    SELECT
    dl.city,
    dt.year,
        COUNT(*) AS traffic_volume
    FROM fact_traffic ft
    JOIN dim_location dl
        ON ft.location_key = dl.location_key
    JOIN dim_time dt
        ON ft.time_key = dt.time_key
    GROUP BY
        dl.city,
        dt.year
    ORDER BY
        dt.year,
        dl.city;"""
elif city!="All"  and area=="All":
    query = f"""
    SELECT
        dl.area,
        dt.year,
        COUNT(*) AS traffic_volume
    FROM fact_traffic ft
    JOIN dim_location dl
    ON ft.location_key = dl.location_key
    JOIN dim_time dt
    ON ft.time_key = dt.time_key
    WHERE city='{city}' GROUP BY 
    dl.area,
    dt.year
ORDER BY 
    dl.area, dt.year;
    """
elif city!="All" and area!="All" and district=="All":
     query = f"""
    SELECT
        dl.district,
        dt.year,
        COUNT(*) AS traffic_volume
    FROM fact_traffic ft
    JOIN dim_location dl
    ON ft.location_key = dl.location_key
    JOIN dim_time dt
    ON ft.time_key = dt.time_key
    WHERE city='{city} AND area='{area}' GROUP BY 
    dl.district,
    dt.year
ORDER BY 
    dl.district, dt.year"""
# elif city!="All" and area!="All" and district!="All" and street=="All":
#     query = f"""
#     SELECT
#         dl.street,
#         dt.year,
#         COUNT(*) AS traffic_volume
#     FROM fact_traffic ft
#     JOIN dim_location dl
#     ON ft.location_key = dl.location_key
#     JOIN dim_time dt
#     ON ft.time_key = dt.time_key
#     WHERE city='{city} AND area='{area}' AND district='{district}'  GROUP BY 
#     dl.street,
#     dt.year
# ORDER BY 
#     dl.street, dt.year"""
# elif city!="All" and area!="All" and district!="All" and street!="All":
#     query = f"""
#     SELECT
#         dl.street,
#         dt.year,
#         COUNT(*) AS traffic_volume
#     FROM fact_traffic ft
#     JOIN dim_location dl
#     ON ft.location_key = dl.location_key
#     JOIN dim_time dt
#     ON ft.time_key = dt.time_key
#     WHERE city='{city} AND area='{area}' AND district='{district}' AND street='{street}'"""
    
    
    
    
    
#     query += """
# GROUP BY
# dl.city,
# dl.district,
# dl.area,
# dl.street,
# dt.year,
# dt.month,
# dt.day,
# dt.hour
# """










df = pd.read_sql(query, engine)




if city == "All" :
    fig = px.bar(
        df,
        x="year",
        y="traffic_volume",
        color="city",
        barmode="group",          
        text="traffic_volume",
        title="🚗 Annual Traffic Volume by City",
        labels={
            "year": "Year",
            "traffic_volume": "Traffic Volume",
            "city": "City"
        }
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        height=650,
        template="plotly_white",
        title_x=0.5,

        xaxis=dict(
            title="Year"
        ),

        yaxis=dict(
            title="Traffic Volume"
        ),

        legend=dict(
            orientation="h",
            y=1.08,
            x=0.25
        )
    )

    st.plotly_chart(fig, use_container_width=True)

elif city != "All" and area == "All":

    # fig = px.bar(
    #     df,
    #     x="year",
    #     y="traffic_volume",
    #     color="area",
    #     barmode="group",
    #     title="Traffic by Area per Year"
    # )

    # st.plotly_chart(fig, use_container_width=True)

   

    fig = px.scatter(
        df,
        x="year",
        y="area",
        size="traffic_volume",
        color="traffic_volume",
        hover_data=["traffic_volume"],
        size_max=60
    )

    st.plotly_chart(fig, use_container_width=True)
# elif city!="All"  and area!= "All" and district != "All":
#     chart = "Bar Chart"

# elif area != "All" and street == "All":
#     chart = "Bar Chart"

# elif street != "All":
#     chart = "Heatmap"

# else:
#     chart = "Sunburst"



# if chart == "Bar Chart":

#     fig = px.bar(
#         df,
#         x="street",
#         y="traffic_volume",
#         color="district",
#         hover_data=[
#             "city",
#             "district",
#             "area",
#             "year",
#             "month",
#             "day",
#             "hour"
#         ],
#         title="Traffic Volume by Street"
#     )

#     st.plotly_chart(fig, use_container_width=True)
    
    
# if chart == "Line Chart":

#     df["date"] = (
#         df["year"].astype(str) + "-" +
#         df["month"].astype(str) + "-" +
#         df["day"].astype(str)
#     )

#     fig = px.line(
#         df,
#         x="hour",
#         y="traffic_volume",
#         color="street",
#         markers=True,
#         hover_data=[
#             "city",
#             "district",
#             "area"
#         ],
#         title="Hourly Traffic"
#     )

#     st.plotly_chart(fig, use_container_width=True)



# if chart == "Line Chart":
    
#     df["date"] = (
#         df["year"].astype(str) + "-" +
#         df["month"].astype(str) + "-" +
#         df["day"].astype(str)
#     )

#     fig = px.line(
#         df,
#         x="hour",
#         y="traffic_volume",
#         color="street",
#         markers=True,
#         hover_data=[
#             "city",
#             "district",
#             "area"
#         ],
#         title="Hourly Traffic"
#     )

#     st.plotly_chart(fig, use_container_width=True)
    


# if chart == "Treemap":
    
#     fig = px.treemap(
#         df,
#         path=[
#             "city",
#             "district",
#             "area",
#             "street"
#         ],
#         values="traffic_volume",
#         color="traffic_volume",
#         hover_data=[
#             "year",
#             "month",
#             "day",
#             "hour"
#         ]
#     )

#     st.plotly_chart(fig, use_container_width=True)
    
    
# if chart == "Sunburst":
    
#     fig = px.sunburst(
#         df,
#         path=[
#             "city",
#             "district",
#             "area",
#             "street"
#         ],
#         values="traffic_volume",
#         color="traffic_volume",
#         hover_data=[
#             "year",
#             "month",
#             "day",
#             "hour"
#         ]
#     )

#     st.plotly_chart(fig, use_container_width=True)
    
    

# if chart == "Heatmap":
   
    # pivot = df.pivot_table(
    #     index="street",
    #     columns="hour",
    #     values="traffic_volume",
    #     aggfunc="sum",
    #     fill_value=0
    # )

    # fig = px.imshow(
    #     pivot,
    #     aspect="auto",
    #     color_continuous_scale="Blues",
    #     title="Hourly Traffic Heatmap"
    # )

    # st.plotly_chart(fig, use_container_width=True)