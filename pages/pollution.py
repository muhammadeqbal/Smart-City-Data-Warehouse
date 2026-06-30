import streamlit as st
import pandas as pd
import plotly.express as px
from config.database import engine

st.title("🏭 Pollution Dashboard")

df = pd.read_sql("""
SELECT 
    dl.city,
    dt.day,
    AVG(fp.pm2_5) as pm25,
    AVG(fp.co2) as co2,
    AVG(fp.no2) as no2
FROM fact_pollution fp
JOIN dim_location dl ON fp.location_key = dl.location_key
JOIN dim_time dt ON fp.time_key = dt.time_key
GROUP BY dl.city, dt.day
""", engine)

fig = px.line(df, x="day", y="pm25", color="city")
st.plotly_chart(fig, use_container_width=True)