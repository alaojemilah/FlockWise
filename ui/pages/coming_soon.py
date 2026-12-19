
import streamlit as st
import pandas as pd
from datetime import date

from src.services.farm_service import get_all_farms
from src.services.flock_service import get_flocks_by_farm_id
from src.services.records_service import (
    save_daily_record,
    get_records_by_flock_id
)


def render_records_page():
    st.title("Daily Farm Records")
    st.caption("Record, monitor and manage your flock's daily activities.")

    farms = get_all_farms()

    if not farms:
        st.warning("No farms registered yet. Register a farm before recording flock activities.")
        return

    farm_options = {
        f"{farm.name}": farm.id
        for farm in farms
    }

    selected_farm = st.selectbox(
        "Select Farm",
        list(farm_options.keys()),
        key="records_farm"
    )

    farm_id = farm_options[selected_farm]
    flocks = get_flocks_by_farm_id(farm_id)

    if not flocks:
        st.info("There are no flocks registered under this farm yet.")
        return

    flock_options = {
        f"{flock.name} ({flock.production_type})": flock.id
        for flock in flocks
    }

    selected_flock = st.selectbox(
        "Select Flock",
        list(flock_options.keys()),
        key="records_flock"
    )

    flock_id = flock_options[selected_flock]

    st.divider()
    st.subheader("Enter Daily Record")

    with st.form("daily_record_form"):

        record_date = st.date_input(
            "Record Date",
            value=date.today(),
            max_value=date.today()
        )

        st.markdown("#### Flock Health")

        col1, col2 = st.columns(2)

        with col1:
            mortality = st.number_input(
                "Mortality",
                min_value=0,
                value=0,
                step=1
            )

        with col2:
            culling = st.number_input(
                "Culling",
                min_value=0,
                value=0,
                step=1
            )

        st.markdown("#### Feed and Water")

        col3, col4 = st.columns(2)

        with col3:
            feed_kg = st.number_input(
                "Feed consumed (kg)",
                min_value=0.0,
                value=0.0,
                step=0.5
            )

        with col4:
            water_liters = st.number_input(
                "Water consumed (litres)",
                min_value=0.0,
                value=0.0,
                step=0.5
            )

        st.markdown("#### Egg Production")

        col5, col6 = st.columns(2)

        with col5:
            eggs_collected = st.number_input(
                "Eggs collected",
                min_value=0,
                value=0,
                step=1
            )

        with col6:
            cracked_eggs = st.number_input(
                "Cracked eggs",
                min_value=0,
                value=0,
                step=1
            )

        st.markdown("#### Health Observations")

        health_observations = st.text_area(
            "Health observations",
            placeholder="Describe any unusual behaviour, symptoms or observations..."
        )

        vaccination_medication = st.text_area(
            "Vaccination and medication",
            placeholder="Record any vaccination, medication or treatment administered..."
        )

        submitted = st.form_submit_button(
            "Save Daily Record",
            type="primary",
            use_container_width=True
        )

        if submitted:
            try:
                if mortality + culling > 0:
                    st.warning(
                        "Check that mortality and culling figures are correct."
                    )

                save_daily_record(
                    flock_id=flock_id,
                    record_date=record_date,
                    mortality=mortality,
                    culling=culling,
                    feed_kg=feed_kg,
                    water_liters=water_liters,
                    eggs_collected=eggs_collected,
                    cracked_eggs=cracked_eggs,
                    health_observations=health_observations,
                    vaccination_medication=vaccination_medication
                )

                st.success("Daily record saved successfully!")

            except Exception as e:
                st.error(f"Unable to save record: {e}")

    st.divider()
    st.subheader("Daily Record History")

    records = get_records_by_flock_id(flock_id)

    if records:
        display_records = []

        for record in records:
            display_records.append({
                "Date": record["record_date"],
                "Mortality": record["mortality"],
                "Culling": record["culling"],
                "Feed (kg)": record["feed_kg"],
                "Water (L)": record["water_liters"],
                "Eggs": record["eggs_collected"],
                "Cracked Eggs": record["cracked_eggs"],
                "Health Notes": record["health_observations"],
                "Treatment": record["vaccination_medication"]
            })

        st.dataframe(
            pd.DataFrame(display_records),
            use_container_width=True,
            hide_index=True
        )

        st.caption(f"{len(records)} daily record(s) saved for this flock.")

    else:
        st.info("No daily records have been entered for this flock yet.")


def render_analytics_page():
    st.title("Production Analytics")
    st.info("Analytics will be connected to the saved daily records in the next step.")


def render_ai_assistant_page():
    st.title("FlockWise AI Assistant")
    st.info("The assistant will be connected to actual farm and flock records in the next step.")
