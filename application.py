
import streamlit as st

st.title("Écosystème méditerranéen")

st.write("Simulation de l'évolution de la végétation")

temperature = st.slider(
    "Température moyenne (°C)",
    min_value=10,
    max_value=40,
    value=25
)

pluie = st.slider(
    "Précipitations annuelles (mm)",
    min_value=100,
    max_value=1000,
    value=500
)

st.write("Température :", temperature, "°C")
st.write("Précipitations :", pluie, "mm/an")

if st.button("Lancer la simulation"):
    st.success("Paramètres enregistrés !")
