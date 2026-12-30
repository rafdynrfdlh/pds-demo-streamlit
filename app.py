from pathlib import Path
import folium
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

st.write("hello")

st.title("Cek Judul dan Status SKP")
st.subheader("Data SKP")

excel_path = Path(__file__).parent / "data_skp.xlsx"
df = pd.read_excel(excel_path, sheet_name="Sheet1")
st.dataframe(df)

st.subheader("Contoh Integrasi Folium + Streamlit")
m = folium.Map(location=[-2.5489, 118.0149], zoom_start=5)
st_folium(m, width=750, height=450)

st.subheader("Pie Chart Keilmuan SKP")
st.caption("Proporsi Judul Penelitian Berdasarkan Keilmuan")

vc = df["keilmuan"].dropna().value_counts()
order = ["e", "E", "D", "C", "B", "A"]
labels = [k for k in order if k in vc.index]
sizes = [vc[k] for k in labels]
colors = ["#8c564b", "#9467bd", "#d62728", "#2ca02c", "#ff7f0e", "#1f77b4"][: len(labels)]

fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(
    sizes,
    labels=labels,
    colors=colors,
    autopct="%1.1f%%",
    startangle=90,
    counterclock=False,
)
ax.axis("equal")
st.pyplot(fig)