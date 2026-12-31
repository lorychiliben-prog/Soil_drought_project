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
    with st.form("parcel_scenario_form"):
        period = st.date_input("Data range (choose a season or a continuous period)",
                               value = (first, last), min_value=first, max_value=last)
        capacity = st.number_input("Soil capacity (mm)", min_value=1.0, value=100.0)
        initial = st.number_input("Initial soil water (mm)", min_value=0.0, value=50.0)
        rain_factor = st.number_input("Rainfall factor", min_value=0.0, value=1.0)
        et0_factor = st.number_input("ET0 demand factor", min_value=0.0, value=1.0)
        submitted = st.form_submit_button("Run simulation")

    if submitted:
        if len(period) != 2:
            st.error("Select both a start date and an end date.")
        elif initial > capacity:
            st.error("Initial water must not exceed soil capacity.")
        else:
            selected = weather.loc[
                weather["date"].between(str(period[0]), str(period[1]))
            ].copy()
            if selected.empty:
                st.error("The selected period has no weather records.")
            else:
                try:
                    scenario = apply_weather_scenario(selected, rain_factor, et0_factor)
                    result = run_parcel_simulation(scenario, capacity, initial)
                except ValueError as error:
                    st.error(str(error))
                else:
                    st.session_state["parcel_result"] = result
                    st.session_state["parcel_scenario"] = {
                        "start": str(period[0]), "end": str(period[1]),
                        "rain_factor": rain_factor, "et0_factor": et0_factor,
                    }

    if "parcel_result" in st.session_state:
        result = st.session_state["parcel_result"]
        daily = result["daily"]
        st.caption(f"Displayed scenario: {st.session_state['parcel_scenario']}")
        st.caption(f"Model parameters: {result['parameters']}")
        st.metric("Days below 30% of capacity", result["dry_days"])
        st.subheader("Soil water (mm)")
        st.line_chart(daily.set_index("date")[["soil_water_mm"]])
        st.subheader("Daily rainfall (mm)")
        st.bar_chart(daily.set_index("date")[["rain_mm"]])
        if "temp_c" in daily.columns:
            st.subheader("Recorded temperature (°C)")
            st.line_chart(daily.set_index("date")[["temp_c"]])
        st.write("Temperature is displayed as recorded. ET0 factors are scenario assumptions.")
        st.subheader("Monthly water totals (mm)")
        st.dataframe(result["monthly"])
        st.download_button(
            "Download daily results", data=daily.to_csv(index=False).encode("utf-8"),
            file_name="parcel_simulation.csv", mime="text/csv",
        )
    render_species_catalog(BASE / "data" / "species.csv")
    render_risk_information()


if __name__ == "__main__":
    main()