import streamlit as st
from src.database import init_db
from src.services.farm_service import create_farm, get_all_farms, get_farm_by_id, update_farm, deactivate_farm, reactivate_farm
from src.services.flock_service import create_flock, get_flocks_by_farm_id, change_flock_status
import sqlite3

# Initialize database
init_db()

st.title("Farm Management")

# Initialize session state
if 'farm_form_visible' not in st.session_state:
    st.session_state.farm_form_visible = False
if 'selected_farm_id' not in st.session_state:
    st.session_state.selected_farm_id = None

# Toggle farm form visibility
if st.button("Register New Farm"):
    st.session_state.farm_form_visible = not st.session_state.farm_form_visible

# Farm registration form
if st.session_state.farm_form_visible:
    with st.form("farm_registration_form"):
        st.subheader("Register New Farm")
        name = st.text_input("Farm Name")
        location = st.text_input("Location (Optional)")
        submitted = st.form_submit_button("Register Farm")
        
        if submitted:
            try:
                farm = create_farm(name, location)
                st.success(f"Farm '{farm.name}' registered successfully!")
                st.session_state.farm_form_visible = False
                st.experimental_rerun()
            except ValueError as e:
                st.error(str(e))
            except Exception as e:
                st.error(f"Error registering farm: {str(e)}")

# Display farms
st.subheader("Registered Farms")

farms = get_all_farms()

if farms:
    for farm in farms:
        with st.expander(f"{farm.name} ({'Active' if farm.is_active else 'Inactive'})"):
            st.write(f"**Location:** {farm.location or 'Not specified'}")
            st.write(f"**Created:** {farm.created_at}")
            st.write(f"**Last Updated:** {farm.updated_at}")
            
            # Farm actions
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                if st.button("View Details", key=f"view_{farm.id}"):
                    st.session_state.selected_farm_id = farm.id
                    
            with col2:
                if farm.is_active:
                    if st.button("Deactivate", key=f"deactivate_{farm.id}"):
                        try:
                            if deactivate_farm(farm.id):
                                st.success("Farm deactivated successfully!")
                                st.experimental_rerun()
                            else:
                                st.error("Failed to deactivate farm.")
                        except Exception as e:
                            st.error(f"Error deactivating farm: {str(e)}")
                else:
                    if st.button("Reactivate", key=f"reactivate_{farm.id}"):
                        try:
                            if reactivate_farm(farm.id):
                                st.success("Farm reactivated successfully!")
                                st.experimental_rerun()
                            else:
                                st.error("Failed to reactivate farm.")
                        except Exception as e:
                            st.error(f"Error reactivating farm: {str(e)}")
            
            with col3:
                if st.button("Manage Flocks", key=f"flocks_{farm.id}"):
                    st.session_state.selected_farm_id = farm.id
                    st.session_state.view = "flocks"
                    
            with col4:
                if st.button("Edit", key=f"edit_{farm.id}"):
                    st.session_state.editing_farm_id = farm.id
else:
    st.info("No farms registered yet. Click 'Register New Farm' to get started.")

# Farm detail view
if st.session_state.selected_farm_id:
    farm = get_farm_by_id(st.session_state.selected_farm_id)
    if farm:
        st.subheader(f"Farm Details: {farm.name}")
        
        # Farm information
        st.write(f"**Name:** {farm.name}")
        st.write(f"**Location:** {farm.location or 'Not specified'}")
        st.write(f"**Status:** {'Active' if farm.is_active else 'Inactive'}")
        st.write(f"**Created:** {farm.created_at}")
        st.write(f"**Last Updated:** {farm.updated_at}")
        
        # Flocks associated with this farm
        flocks = get_flocks_by_farm_id(farm.id)
        if flocks:
            st.subheader("Associated Flocks")
            for flock in flocks:
                col1, col2, col3, col4 = st.columns([3, 2, 2, 1])
                col1.write(f"**{flock.name}** ({flock.production_type})")
                col2.write(f"Status: {flock.status}")
                col3.write(f"Population: {flock.initial_population}")
                with col4:
                    if st.button("Details", key=f"flock_detail_{flock.id}"):
                        st.info(f"Flock: {flock.name}\nStatus: {flock.status}\nPopulation: {flock.initial_population}")
        else:
            st.info("No flocks registered for this farm.")
        
        # Back button
        if st.button("Back to Farms"):
            st.session_state.selected_farm_id = None
            st.experimental_rerun()