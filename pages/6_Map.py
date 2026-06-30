import streamlit as st
import pandas as pd
import pydeck as pdk
from config.database import engine

st.set_page_config(layout="wide")
st.title("🗺 Smart City Map Dashboard")

df = pd.read_sql("""
SELECT 
    dl.city,
    dl.latitude,
    dl.longitude,
    COUNT(*) as traffic_volume
FROM fact_traffic ft
JOIN dim_location dl ON ft.location_key = dl.location_key
GROUP BY dl.city, dl.latitude, dl.longitude
""", engine)

# Normalize size
df["size"] = df["traffic_volume"] / df["traffic_volume"].max() * 10000

layer = pdk.Layer(
    "ScatterplotLayer",
    data=df,
    get_position=["longitude", "latitude"],
    get_radius="size",
    get_color=[255, 0, 0, 160],
    pickable=True
)

view_state = pdk.ViewState(
    latitude=df["latitude"].mean(),
    longitude=df["longitude"].mean(),
    zoom=5
)

st.pydeck_chart(pdk.Deck(
    layers=[layer],
    initial_view_state=view_state,
    tooltip={"text": "{city}\nTraffic: {traffic_volume}"}
))