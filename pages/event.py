import streamlit as st
import pandas as pd
from config.database import engine

st.title("📍 Events Dashboard")

df = pd.read_sql("""
SELECT 
    dl.city,
    de.event_type,
    COUNT(*) as total
FROM fact_traffic ft
JOIN dim_location dl ON ft.location_key = dl.location_key
JOIN dim_event de ON ft.event_key = de.event_key
GROUP BY dl.city, de.event_type
""", engine)

st.dataframe(df)