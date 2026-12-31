from pathlib import Path

import streamlit as st

from meddroughtpy.io_data import load_weather
from meddroughtpy.project import run_parcel_simulation
from meddroughtpy.scenarios import apply_weather_scenario
from meddroughtpy.species import load_species_catalog

BASE = Path(__file__).resolve().parents[1]


def render_project_profile():
    """ Show only the public identity and project details supplied so far."""
    st.caption("A student project by Lorenzo Bensid")
    with st.expander("About Lorenzo's project"):
        st.write("Mediterranean soil parcel explorer")
        st.write(
            "A learning project in Python and environmental modelling. "
            "Explore how rainfall and evapotranspiration change soil water."
        )
        st.markdown(
            "[Explore the source code on GitHub]"
            "(https://github.com/lorychiliben-prog/Soil_drought_project)"
        )

def render_risk_information():
    """ Explain missing risk inputs and link to current official information."""
    st.subheader("Fire and flood information")
    st.info(
        "This teaching model calculates soil water. It does not yet calculate "
        "validated fire or flood risk. Wind, humidity, storm timing and "
        "parcel characteristics need additional data and methods."
    )
    st.write(
        "The simulation replays historical or scenario weather. "
        "The official links below provide current information."
    )
    st.markdown(
        "[Météo des forêts](https://meteofrance.com/meteo-des-forets)  \n"
        "[Météo-France vigilance](https://vigilance.meteofrance.fr/fr)  \n"
        "[Vigicrues](https://www.vigicrues.gouv.fr/)"
    )


def render_species_catalog(path):
    """Display user-reviewed records when a catalogue has been supplied."""
    st.subheader("Flora and fauna observations")
    if not path.exists():
        st.info("Add reviewed observations to data/species.csv to start the catalogue.")
        return
    try:
        records = load_species_catalog(path)
    except (OSError, ValueError) as error:
        st.error(f"Cannot load species catalogue: {error}")
        return
    if records.empty:
        st.info("The catalogue is ready for its first rewied observation.")
    else:
        st.dataframe(records, hide_index=True)


def main():
    """Collect a scenario and display real calculation from the shared model."""
    st.set_page_config(page_title="Lorenzo's soil parcel explorer", layout="wide")
    st.title("Mediterranean soil parcel explorer")
    render_project_profile()

    try:
        weather = load_weather(BASE / "data" / "raw" / "marseille_weather.csv")
    except (OSError, ValueError) as error:
        st.error(f"Cannot load weather: {error}")
        return

    first = weather["date"].min().date()
    last = weather["date"].max().date()