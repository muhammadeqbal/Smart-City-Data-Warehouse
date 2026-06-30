import streamlit as st
import pandas as pd
import plotly.express as px
from config.database import engine

st.set_page_config(layout="wide")
st.title("📊 Traffic vs Pollution Analytics")

df = pd.read_sql("""
SELECT 
    dl.city,
    dt.year,
    COUNT(ft.id) as traffic_volume,
    AVG(fp.pm2_5) as pm25,
    AVG(fp.co2) as co2
FROM fact_traffic ft
JOIN fact_pollution fp ON ft.location_key = fp.location_key
JOIN dim_location dl ON dl.location_key = ft.location_key
JOIN dim_time dt ON dt.time_key = ft.time_key
GROUP BY dl.city, dt.year
""", engine)

# Scatter correlation
fig = px.scatter(
    df,
    x="traffic_volume",
    y="pm25",
    color="city",
    size="co2",
    title="Traffic vs Pollution Correlation"
)

st.plotly_chart(fig, use_container_width=True)