import streamlit as st
import pandas as pd
from config.database import engine

st.title("🔍 Drill Down Analysis")
cities = pd.read_sql("SELECT DISTINCT city FROM dim_location", engine)

city = st.selectbox("Select City", cities["city"])

df = pd.read_sql(f"""
SELECT 
    dl.city,
    dl.district,
    dt.hour,
    COUNT(*) as traffic_volume
FROM fact_traffic ft
JOIN dim_location dl ON ft.location_key = dl.location_key
JOIN dim_time dt ON ft.time_key = dt.time_key
WHERE dl.city = '{city}'
GROUP BY dl.city, dl.district, dt.hour
""", engine)

st.dataframe(df)

st.line_chart(df.pivot(index="hour", columns="district", values="traffic_volume"))