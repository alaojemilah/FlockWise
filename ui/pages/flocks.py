import streamlit as st
from src.database import init_db
from src.services.farm_service import get_active_farms, get_farm_by_id
from src.services.flock_service import create_flock, get_flocks_by_farm_id, change_flock_status, get_flock_by_id
from src.models.flock import Flock
import sqlite3

# Initialize database
init_db()

st.title("Flock Management")

# Initialize session state
if 'flock_form_visible' not in st.session_state:
    st.session_state.flock_form_visible = False
if 'selected_farm_id' not in st.session_state:
    st.session_state.selected_farm_id = None

# Get available farms for selection
farms = get_active_farms()

# Toggle flock form visibility
if st.button("Register New Flock"):
    st.session_state.flock_form_visible = not st.session_state.flock_form_visible

# Flock registration form
if st.session_state.flock_form_visible:
    with st.form("flock_registration_form"):
        st.subheader("Register New Flock")
        
        # Farm selection
        farm_options = {farm.name: farm.id for farm in farms}
        selected_farm_name = st.selectbox("Select Farm", list(farm_options.keys()) if farm_options else [])
        
        # Flock details
        name = st.text_input("Flock Name")
        breed = st.text_input("Breed/Strain (Optional)")
        production_type = st.selectbox("Production Type", ["layers", "broilers", "breeders"])
        initial_population = st.number_input("Initial Population", min_value=1, value=1)
        placement_date = st.date_input("Placement/Hatch Date").strftime('%Y-%m-%d')
        
        submitted = st.form_submit_button("Register Flock")
        
        if submitted:
            try:
                if not selected_farm_name:
                    st.error("Please select a farm")
                else:
                    farm_id = farm_options[selected_farm_name]
                    flock = create_flock(farm_id, name, production_type, initial_population, placement_date, breed)
                    st.success(f"Flock '{flock.name}' registered successfully!")
                    st.session_state.flock_form_visible = False
                    st.experimental_rerun()
            except ValueError as e:
                st.error(str(e))
            except Exception as e:
                st.error(f"Error registering flock: {str(e)}")

# Farm selection for viewing flocks
st.subheader("View Flocks by Farm")

if farms:
    farm_names = [farm.name for farm in farms]
    selected_farm_name_view = st.selectbox("Select Farm to View Flocks", farm_names)
    
    if selected_farm_name_view:
        selected_farm_id = next((farm.id for farm in farms if farm.name == selected_farm_name_view), None)
        if selected_farm_id:
            flocks = get_flocks_by_farm_id(selected_farm_id)
            
            if flocks:
                st.write(f"### Flocks for {selected_farm_name_view}")
                for flock in flocks:
                    with st.expander(f"{flock.name} ({flock.status})"):
                        st.write(f"**Breed:** {flock.breed or 'Not specified'}")
                        st.write(f"**Production Type:** {flock.production_type}")
                        st.write(f"**Initial Population:** {flock.initial_population}")
                        st.write(f"**Placement Date:** {flock.placement_date}")
                        st.write(f"**Status:** {flock.status}")
                        st.write(f"**Created:** {flock.created_at}")
                        
                        # Status change options
                        st.subheader("Update Status")
                        new_status = st.selectbox(
                            "Change Status", 
                            ["planned", "active", "closed", "sold"],
                            index=["planned", "active", "closed", "sold"].index(flock.status),
                            key=f"status_{flock.id}"
                        )
                        
                        if new_status != flock.status:
                            if st.button("Update Status", key=f"update_status_{flock.id}"):
                                try:
                                    if change_flock_status(flock.id, new_status):
                                        st.success("Status updated successfully!")
                                        st.experimental_rerun()
                                    else:
                                        st.error("Failed to update status.")
                                except Exception as e:
                                    st.error(f"Error updating status: {str(e)}")
            else:
                st.info("No flocks registered for this farm.")
else:
    st.info("No active farms available. Please register a farm first.")

# Back to main menu
if st.button("Back to Main Menu"):
    st.experimental_rerun()