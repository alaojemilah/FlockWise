
import streamlit as st
from datetime import date
from collections import defaultdict

from src.database.connection import init_db

from src.services.farm_service import (
    create_farm,
    get_all_farms,
    update_farm,
    deactivate_farm,
    reactivate_farm,
)

from src.services.flock_service import (
    create_flock,
    get_all_flocks,
    get_flocks_by_farm_id,
    change_flock_status,
)

from src.services.records_service import (
    save_daily_record,
    get_all_records,
    get_records_by_flock_id,
)


# =========================================================
# CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="FlockWise | Poultry Farm Management",
    page_icon="🐔",
    layout="wide",
    initial_sidebar_state="expanded",
)

FOREST_GREEN = "#174D32"
LIME_GREEN = "#A4DC45"
WARM_IVORY = "#F4F1E5"
CHARCOAL = "#293D2D"

init_db()


# =========================================================
# HELPERS
# =========================================================

def value(item, key, default=None):
    if item is None:
        return default

    try:
        return item[key]
    except (KeyError, TypeError, IndexError):
        return getattr(item, key, default)


def display_name(item):
    return str(value(item, "name", "Unnamed"))


def navigate_to(page):
    st.session_state.current_page = page
    st.rerun()


def show_error(error):
    st.error(str(error))


# =========================================================
# DEMO DATA
# Only seed a completely empty database.
# Never overwrite existing farm or flock data.
# =========================================================

def seed_demo_data():
    try:
        farms = get_all_farms()
        flocks = get_all_flocks()

        if not farms and not flocks:
            farm_id = create_farm(
                name="Green Valley Poultry Farm",
                location="Ibadan, Oyo State",
            )

            create_flock(
                farm_id=farm_id,
                name="Layer House 1",
                production_type="layers",
                initial_population=5000,
                placement_date=date(2023, 1, 15),
                breed="Hy-Line Brown",
            )

            create_flock(
                farm_id=farm_id,
                name="Broiler Batch A",
                production_type="broilers",
                initial_population=2500,
                placement_date=date(2023, 3, 10),
                breed="Ross 308",
            )

            create_flock(
                farm_id=farm_id,
                name="Breeder Flock",
                production_type="breeders",
                initial_population=1000,
                placement_date=date(2022, 12, 1),
                breed="ISA Warren",
            )

    except Exception as error:
        st.warning(f"Sample data could not be created: {error}")


seed_demo_data()


# =========================================================
# SESSION STATE
# =========================================================

if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"


# =========================================================
# CUSTOM STYLING
# =========================================================

st.markdown(
    """
    <style>
    .stApp {
        background-color: #F4F1E5;
        color: #293D2D;
    }

    h1, h2, h3 {
        color: #174D32;
    }

    [data-testid="stSidebar"] {
        background-color: #174D32 !important;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] * {
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] .stCaption,
    [data-testid="stSidebar"] small {
        color: #E6EFE8 !important;
    }

    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
        background-color: #174D32 !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(255,255,255,0.18) !important;
        border-radius: 8px !important;
        text-align: left !important;
        min-height: 43px;
    }

    [data-testid="stSidebar"] .stButton > button p {
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: #286343 !important;
        border-color: #A4DC45 !important;
    }

    [data-testid="stSidebar"] .stButton > button[kind="primary"] {
        background-color: #A4DC45 !important;
        color: #174D32 !important;
        border: none !important;
    }

    [data-testid="stSidebar"] .stButton > button[kind="primary"] p {
        color: #174D32 !important;
        font-weight: 600;
    }

    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E4E6DF;
        padding: 15px;
        border-radius: 12px;
    }

    div[data-testid="stForm"] {
        background-color: #FFFFFF;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E4E6DF;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 12px;
    }

    div.stButton > button[kind="primary"] {
        background-color: #174D32;
        color: #FFFFFF;
        border: none;
    }

    div.stButton > button[kind="primary"]:hover {
        background-color: #286343;
        color: #FFFFFF;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

pages = [
    ("🏠", "Dashboard"),
    ("🏡", "Farm Management"),
    ("🐔", "Flock Management"),
    ("📝", "Records"),
    ("📊", "Analytics"),
    ("🤖", "AI Assistant"),
]

with st.sidebar:
    st.markdown("# 🐔 FlockWise")
    st.markdown(
    """
    <p style="
        color: #A4DC45;
        font-size: 15px;
        font-weight: 700;
        margin-top: -8px;
        margin-bottom: 18px;
        letter-spacing: 0.3px;
    ">
        Know Your Flock. Grow Your Farm.
    </p>
    """,
    unsafe_allow_html=True,
)

    st.divider()

    for icon, page_name in pages:
        selected = st.session_state.current_page == page_name

        if st.button(
            f"{icon}  {page_name}",
            key=f"navigation_{page_name}",
            type="primary" if selected else "secondary",
            use_container_width=True,
        ):
            navigate_to(page_name)

    st.divider()
    st.caption("Poultry Farm Management Platform")


# =========================================================
# DASHBOARD
# =========================================================

def render_dashboard():

    st.title("Welcome to FlockWise!")

    st.subheader(
        "Smarter Decisions. Healthier Flocks. Greater Productivity."
    )

    st.write(
        "Manage your poultry farms, organise flock records, monitor "
        "daily activities and use farm data to make more informed "
        "management decisions."
    )

    st.divider()

    st.markdown("### Transform Your Poultry Farm Management")

    st.write(
        "FlockWise brings farm management, flock management and "
        "daily record keeping together in one place."
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "Explore Farms",
            type="primary",
            use_container_width=True,
        ):
            navigate_to("Farm Management")

    with col2:
        if st.button(
            "Explore Flocks",
            use_container_width=True,
        ):
            navigate_to("Flock Management")

    st.divider()

    st.markdown("### How FlockWise Helps You")

    steps = [
        (
            "🏡",
            "1. Register Your Farm",
            "Add your farm details and location.",
        ),
        (
            "🐔",
            "2. Manage Your Flocks",
            "Create and manage poultry flocks.",
        ),
        (
            "📝",
            "3. Record Daily Data",
            "Track production, feeding and health.",
        ),
        (
            "📊",
            "4. Get Insights",
            "Use farm information to support decisions.",
        ),
    ]

    columns = st.columns(4)

    for column, (icon, heading, description) in zip(columns, steps):
        with column:
            with st.container(border=True):
                st.markdown(f"## {icon}")
                st.markdown(f"**{heading}**")
                st.caption(description)

    st.divider()

    st.markdown("### Key Benefits")

    benefits = [
        "Better Farm Organisation",
        "Improved Flock Management",
        "Data-Informed Decisions",
        "More Efficient Poultry Operations",
    ]

    columns = st.columns(4)

    for column, benefit in zip(columns, benefits):
        with column:
            with st.container(border=True):
                st.markdown(f"**{benefit}**")


# =========================================================
# FARM MANAGEMENT
# =========================================================

def render_farms():

    st.title("Farm Management")

    st.write(
        "Register, manage and monitor your poultry farms."
    )

    with st.expander("➕ Register a New Farm"):

        with st.form("register_farm_form"):

            farm_name = st.text_input("Farm Name")
            farm_location = st.text_input("Farm Location")

            submitted = st.form_submit_button(
                "Register Farm",
                type="primary",
                use_container_width=True,
            )

            if submitted:

                if not farm_name.strip():
                    st.error("Please enter a farm name.")

                else:
                    try:
                        create_farm(
                            name=farm_name.strip(),
                            location=farm_location.strip() or None,
                        )

                        st.success("Farm registered successfully.")
                        st.rerun()

                    except Exception as error:
                        show_error(error)

    st.divider()
    st.subheader("Registered Farms")

    farms = get_all_farms()

    if not farms:
        st.info("No farms have been registered yet.")
        return

    for farm in farms:

        farm_id = value(farm, "id")
        farm_name = display_name(farm)
        location = value(farm, "location", "Not specified")
        is_active = bool(value(farm, "is_active", True))

        status_text = "Active" if is_active else "Inactive"

        with st.expander(
            f"🏡 {farm_name} | {status_text}"
        ):

            st.write(f"**Location:** {location or 'Not specified'}")
            st.write(f"**Status:** {status_text}")

            farm_flocks = get_flocks_by_farm_id(farm_id)

            st.write(f"**Registered flocks:** {len(farm_flocks)}")

            st.divider()
            st.markdown("#### Edit Farm Details")

            with st.form(f"edit_farm_{farm_id}"):

                new_name = st.text_input(
                    "Farm Name",
                    value=farm_name,
                    key=f"farm_name_{farm_id}",
                )

                new_location = st.text_input(
                    "Farm Location",
                    value=location or "",
                    key=f"farm_location_{farm_id}",
                )

                save_changes = st.form_submit_button(
                    "Save Changes"
                )

                if save_changes:

                    if not new_name.strip():
                        st.error("Farm name cannot be empty.")

                    else:
                        try:
                            update_farm(
                                farm_id,
                                name=new_name.strip(),
                                location=new_location.strip() or None,
                            )

                            st.success("Farm details updated.")
                            st.rerun()

                        except Exception as error:
                            show_error(error)

            col1, col2 = st.columns(2)

            with col1:

                if is_active:

                    if st.button(
                        "Deactivate Farm",
                        key=f"deactivate_{farm_id}",
                        use_container_width=True,
                    ):

                        try:
                            deactivate_farm(farm_id)
                            st.success("Farm deactivated.")
                            st.rerun()

                        except Exception as error:
                            show_error(error)

                else:

                    if st.button(
                        "Reactivate Farm",
                        key=f"reactivate_{farm_id}",
                        use_container_width=True,
                    ):

                        try:
                            reactivate_farm(farm_id)
                            st.success("Farm reactivated.")
                            st.rerun()

                        except Exception as error:
                            show_error(error)

            with col2:

                if st.button(
                    "Manage Flocks",
                    key=f"manage_flocks_{farm_id}",
                    use_container_width=True,
                ):
                    navigate_to("Flock Management")


# =========================================================
# FLOCK MANAGEMENT
# =========================================================

def render_flocks():

    st.title("Flock Management")

    st.write(
        "Register poultry flocks, view flock details and update flock status."
    )

    farms = get_all_farms()

    active_farms = [
        farm for farm in farms
        if bool(value(farm, "is_active", True))
    ]

    with st.expander("➕ Register New Flock"):

        if not active_farms:

            st.info(
                "Register or reactivate a farm before adding a new flock."
            )

        else:

            with st.form("register_flock_form"):

                selected_farm = st.selectbox(
                    "Select Farm",
                    active_farms,
                    format_func=display_name,
                )

                flock_name = st.text_input("Flock Name")
                breed = st.text_input("Breed")

                production_type = st.selectbox(
                    "Production Type",
                    ["layers", "broilers", "breeders"],
                )

                population = st.number_input(
                    "Initial Population",
                    min_value=1,
                    step=1,
                    value=500,
                )

                placement_date = st.date_input(
                    "Placement Date",
                    value=date.today(),
                    max_value=date.today(),
                )

                submitted = st.form_submit_button(
                    "Register Flock",
                    type="primary",
                    use_container_width=True,
                )

                if submitted:

                    if not flock_name.strip():

                        st.error("Please enter a flock name.")

                    else:

                        try:
                            create_flock(
                                farm_id=value(selected_farm, "id"),
                                name=flock_name.strip(),
                                production_type=production_type,
                                initial_population=int(population),
                                placement_date=placement_date,
                                breed=breed.strip() or None,
                            )

                            st.success("Flock registered successfully.")
                            st.rerun()

                        except Exception as error:
                            show_error(error)

    st.divider()
    st.subheader("View Flocks by Farm")

    if not farms:
        st.info("No farms have been registered. Register a farm first.")
        return

    selected_farm = st.selectbox(
        "Select Farm to View Flocks",
        farms,
        format_func=display_name,
        key="flock_farm_filter",
    )

    farm_id = value(selected_farm, "id")
    flocks = get_flocks_by_farm_id(farm_id)

    if not flocks:
        st.info("No flocks registered for this farm yet.")
        return

    for flock in flocks:

        flock_id = value(flock, "id")
        flock_name = display_name(flock)
        status = value(flock, "status", "planned")

        with st.expander(
            f"🐔 {flock_name} | {status.title()}"
        ):

            st.write(
                f"**Breed:** {value(flock, 'breed', 'Not specified')}"
            )

            st.write(
                f"**Production Type:** "
                f"{str(value(flock, 'production_type', 'Unknown')).title()}"
            )

            st.write(
                f"**Initial Population:** "
                f"{value(flock, 'initial_population', 0):,}"
            )

            st.write(
                f"**Placement Date:** "
                f"{value(flock, 'placement_date', 'Not specified')}"
            )

            st.write(f"**Current Status:** {status.title()}")

            st.divider()
            st.markdown("#### Update Flock Status")

            status_options = [
                "planned",
                "active",
                "closed",
                "sold",
            ]

            current_status = (
                status if status in status_options else "planned"
            )

            new_status = st.selectbox(
                "Select Status",
                status_options,
                index=status_options.index(current_status),
                key=f"flock_status_{flock_id}",
            )

            if st.button(
                "Update Status",
                key=f"update_flock_status_{flock_id}",
            ):

                try:
                    change_flock_status(
                        flock_id,
                        new_status,
                    )

                    st.success("Flock status updated.")
                    st.rerun()

                except Exception as error:
                    show_error(error)


# =========================================================
# DAILY RECORDS
# =========================================================

def render_records():

    st.title("Daily Farm Records")

    st.write(
        "Record, monitor and manage your flock's daily activities."
    )

    farms = get_all_farms()

    if not farms:
        st.info("Register a farm before recording daily activities.")
        return

    selected_farm = st.selectbox(
        "Select Farm",
        farms,
        format_func=display_name,
        key="records_farm",
    )

    farm_id = value(selected_farm, "id")
    flocks = get_flocks_by_farm_id(farm_id)

    if not flocks:

        st.info(
            "There are no flocks registered under this farm yet. "
            "Go to Flock Management and register a flock first."
        )

        return

    selected_flock = st.selectbox(
        "Select Flock",
        flocks,
        format_func=display_name,
        key="records_flock",
    )

    flock_id = value(selected_flock, "id")

    st.divider()
    st.subheader("Enter Daily Record")

    with st.form("daily_record_form"):

        record_date = st.date_input(
            "Record Date",
            value=date.today(),
            max_value=date.today(),
        )

        col1, col2 = st.columns(2)

        with col1:

            mortality = st.number_input(
                "Mortality",
                min_value=0,
                step=1,
                value=0,
            )

            culling = st.number_input(
                "Culling",
                min_value=0,
                step=1,
                value=0,
            )

            feed_kg = st.number_input(
                "Feed Consumed (kg)",
                min_value=0.0,
                step=0.1,
                value=0.0,
            )

            water_liters = st.number_input(
                "Water Consumed (litres)",
                min_value=0.0,
                step=0.1,
                value=0.0,
            )

        with col2:

            eggs_collected = st.number_input(
                "Eggs Collected",
                min_value=0,
                step=1,
                value=0,
            )

            cracked_eggs = st.number_input(
                "Cracked Eggs",
                min_value=0,
                step=1,
                value=0,
            )

        health_observations = st.text_area(
            "Health Observations",
            placeholder="Describe any health issues or observations...",
        )

        vaccination_medication = st.text_area(
            "Vaccination / Medication",
            placeholder="Enter vaccinations or medication administered...",
        )

        submitted = st.form_submit_button(
            "Save Daily Record",
            type="primary",
            use_container_width=True,
        )

        if submitted:

            try:
                save_daily_record(
                    flock_id=flock_id,
                    record_date=record_date,
                    mortality=int(mortality),
                    culling=int(culling),
                    feed_kg=float(feed_kg),
                    water_liters=float(water_liters),
                    eggs_collected=int(eggs_collected),
                    cracked_eggs=int(cracked_eggs),
                    health_observations=health_observations.strip(),
                    vaccination_medication=(
                        vaccination_medication.strip()
                    ),
                )

                st.success("Daily record saved successfully.")
                st.rerun()

            except Exception as error:
                show_error(error)

    st.divider()
    st.subheader("Record History")

    records = get_records_by_flock_id(flock_id)

    if not records:

        st.info("No daily records have been saved for this flock.")

    else:

        st.dataframe(
            [dict(record) for record in records],
            use_container_width=True,
            hide_index=True,
        )


# =========================================================
# ANALYTICS
# =========================================================

    
def render_analytics():

    st.title("Production Analytics")

    st.write(
        "Review production and operational figures calculated "
        "from your saved daily farm records."
    )

    records = get_all_records()
    flocks = get_all_flocks()
    farms = get_all_farms()

    if not flocks and not records:
        st.info(
            "No farm or flock records are available yet. "
            "Register a farm and flock, then add daily records."
        )
        return

    flock_lookup = {
        str(value(flock, "id")): flock
        for flock in flocks
    }

    farm_lookup = {
        str(value(farm, "id")): farm
        for farm in farms
    }

    summaries = defaultdict(
        lambda: {
            "records": 0,
            "mortality": 0,
            "culling": 0,
            "eggs": 0,
            "feed_kg": 0.0,
            "water_liters": 0.0,
            "cracked": 0,
            "live_bird_days": 0,
            "production_eggs": 0,
        }
    )

    daily_data = defaultdict(dict)

    total_mortality = 0
    total_culling = 0
    total_feed = 0.0
    total_water = 0.0
    total_eggs = 0
    total_cracked = 0

    # Collect saved daily records.
    for record in records:

        flock_id = str(value(record, "flock_id"))

        mortality = int(value(record, "mortality", 0) or 0)
        culling = int(value(record, "culling", 0) or 0)
        eggs = int(value(record, "eggs_collected", 0) or 0)
        cracked = int(value(record, "cracked_eggs", 0) or 0)
        feed = float(value(record, "feed_kg", 0) or 0)
        water = float(value(record, "water_liters", 0) or 0)

        summary = summaries[flock_id]

        summary["records"] += 1
        summary["mortality"] += mortality
        summary["culling"] += culling
        summary["eggs"] += eggs
        summary["cracked"] += cracked
        summary["feed_kg"] += feed
        summary["water_liters"] += water

        total_mortality += mortality
        total_culling += culling
        total_eggs += eggs
        total_cracked += cracked
        total_feed += feed
        total_water += water

        record_date = value(record, "record_date")

        if record_date:

            date_key = str(record_date)

            day = daily_data[flock_id].setdefault(
                date_key,
                {
                    "mortality": 0,
                    "culling": 0,
                    "eggs": 0,
                }
            )

            day["mortality"] += mortality
            day["culling"] += culling
            day["eggs"] += eggs

    # Include registered flocks even if they have no daily records.
    for flock in flocks:
        flock_id = str(value(flock, "id"))
        _ = summaries[flock_id]

    total_birds_left = 0
    total_live_bird_days = 0
    total_production_eggs = 0

    production_trend = defaultdict(int)
    summary_rows = []

    # Calculate population and production separately for each flock.
    for flock_id, summary in summaries.items():

        flock = flock_lookup.get(flock_id)

        if flock:

            initial_population = int(
                value(flock, "initial_population", 0) or 0
            )

            production_type = str(
                value(flock, "production_type", "")
            ).strip().lower()

            flock_name = display_name(flock)

            farm = farm_lookup.get(
                str(value(flock, "farm_id"))
            )

            farm_name = display_name(farm) if farm else "Unknown"

        else:

            initial_population = 0
            production_type = ""
            flock_name = f"Flock {flock_id}"
            farm_name = "Unknown"

        # Current population after all recorded losses.
        birds_left = max(
            0,
            initial_population
            - summary["mortality"]
            - summary["culling"]
        )

        total_birds_left += birds_left

        # Egg production applies only to layers and breeders.
        flock_live_bird_days = 0
        flock_production_eggs = 0
        live_birds = initial_population

        if production_type in ("layers", "breeders"):

            for date_key in sorted(daily_data[flock_id]):

                day = daily_data[flock_id][date_key]

                # Opening population before current-day losses.
                flock_live_bird_days += live_birds

                flock_production_eggs += day["eggs"]

                production_trend[date_key] += day["eggs"]

                # Current-day losses affect subsequent days.
                live_birds = max(
                    0,
                    live_birds
                    - day["mortality"]
                    - day["culling"]
                )

        summary["live_bird_days"] = flock_live_bird_days
        summary["production_eggs"] = flock_production_eggs

        total_live_bird_days += flock_live_bird_days
        total_production_eggs += flock_production_eggs

        egg_production = (
            flock_production_eggs / flock_live_bird_days * 100
            if flock_live_bird_days > 0
            else None
        )

        summary_rows.append({
            "Flock": flock_name,
            "Farm": farm_name,
            "Records": summary["records"],
            "Birds Left": birds_left,
            "Mortality": summary["mortality"],
            "Culling": summary["culling"],
            "Eggs Collected": summary["eggs"],
            "Egg Production (%)": (
                f"{egg_production:.2f}%"
                if egg_production is not None
                else "N/A"
            ),
            "Live Bird Days": flock_live_bird_days,
            "Feed (kg)": round(summary["feed_kg"], 2),
            "Water (L)": round(summary["water_liters"], 2),
        })

    overall_egg_production = (
        total_production_eggs / total_live_bird_days * 100
        if total_live_bird_days > 0
        else None
    )

    cracked_percentage = (
        total_cracked / total_eggs * 100
        if total_eggs > 0
        else 0
    )

    # Overall recorded figures.
    st.subheader("Overall Recorded Figures")

    columns = st.columns(3)

    columns[0].metric(
        "Current Birds Left",
        f"{total_birds_left:,}",
    )

    columns[1].metric(
        "Total Mortality",
        f"{total_mortality:,}",
    )

    columns[2].metric(
        "Total Culling",
        f"{total_culling:,}",
    )

    columns = st.columns(3)

    columns[0].metric(
        "Eggs Collected",
        f"{total_eggs:,}",
    )

    columns[1].metric(
        "Egg Production",
        (
            f"{overall_egg_production:.2f}%"
            if overall_egg_production is not None
            else "N/A"
        ),
    )

    columns[2].metric(
        "Live Bird Days",
        f"{total_live_bird_days:,}",
    )

    columns = st.columns(3)

    columns[0].metric(
        "Feed Consumed",
        f"{total_feed:,.1f} kg",
    )

    columns[1].metric(
        "Water Consumed",
        f"{total_water:,.1f} L",
    )

    columns[2].metric(
        "Cracked Eggs",
        f"{total_cracked:,}",
    )

    st.metric(
        "Cracked Eggs Percentage",
        f"{cracked_percentage:.2f}%",
    )

    # Production trend.
    st.divider()
    st.subheader("Egg Production Trend")

    if production_trend:

        trend_rows = [
            {
                "Date": date_key,
                "Eggs Collected": eggs,
            }
            for date_key, eggs in sorted(production_trend.items())
        ]

        st.line_chart(
            trend_rows,
            x="Date",
            y="Eggs Collected",
        )

    else:

        st.info(
            "No dated layer or breeder production records "
            "are available for the trend chart."
        )

    # Flock-level summary.
    st.divider()
    st.subheader("Flock Record Summary")

    if summary_rows:
        st.dataframe(
            summary_rows,
            use_container_width=True,
            hide_index=True,
       )
    else:
        st.info("No flock records are available for the summary.")

    st.caption(
        "Figures are calculated from saved daily records. "
        "Bird population includes all registered flocks. "
        "Egg production includes layers and breeders only. "
        "Records without dates are excluded from live-bird-day "
        "and production-rate calculations."
    )

# =========================================================
# AI ASSISTANT
# =========================================================

def render_ai_assistant():

    import time
    from google import genai

    st.title("FlockWise AI Assistant")

    st.write(
        "Review recorded farm activity, receive data-grounded "
        "management prompts and ask questions about your farm."
    )

    records = get_all_records()
    flocks = get_all_flocks()

    if not records:

        st.info(
            "There are no saved records to analyse yet. "
            "Add daily flock records to receive guidance."
        )

        return

    flock_lookup = {
        str(value(flock, "id")): flock
        for flock in flocks
    }

    # --------------------------------------------------
    # 1. FLOCK RECORD REVIEW AND RULE-BASED GUIDANCE
    # --------------------------------------------------

    st.subheader("Flock Record Review")

    for flock_id, flock in flock_lookup.items():

        flock_records = [
            record for record in records
            if str(value(record, "flock_id")) == flock_id
        ]

        if not flock_records:
            continue

        flock_records.sort(
            key=lambda record: str(
                value(record, "record_date", "")
            )
        )

        latest = flock_records[-1]

        mortality = int(
            value(latest, "mortality", 0) or 0
        )

        culling = int(
            value(latest, "culling", 0) or 0
        )

        eggs = int(
            value(latest, "eggs_collected", 0) or 0
        )

        cracked = int(
            value(latest, "cracked_eggs", 0) or 0
        )

        feed = float(
            value(latest, "feed_kg", 0) or 0
        )

        water = float(
            value(latest, "water_liters", 0) or 0
        )

        with st.expander(display_name(flock)):

            st.write(
                f"**Latest record date:** "
                f"{value(latest, 'record_date', 'Unknown')}"
            )

            st.write(f"**Mortality recorded:** {mortality}")
            st.write(f"**Culling recorded:** {culling}")
            st.write(f"**Eggs collected:** {eggs}")
            st.write(f"**Cracked eggs:** {cracked}")
            st.write(f"**Feed recorded:** {feed:.1f} kg")
            st.write(f"**Water recorded:** {water:.1f} litres")

            st.divider()
            st.markdown("#### Record-Based Guidance")

            guidance_count = 0

            if mortality > 0:

                st.warning(
                    "Mortality was recorded. Review the flock's "
                    "health observations and investigate possible causes."
                )

                guidance_count += 1

            if culling > 0:

                st.warning(
                    "Culling was recorded. Review the reasons for "
                    "culling and monitor the affected flock."
                )

                guidance_count += 1

            if eggs > 0 and cracked > 0:

                cracked_percentage = (cracked / eggs) * 100

                st.info(
                    f"Cracked eggs represent {cracked_percentage:.2f}% "
                    "of eggs collected in this record. Review egg "
                    "handling, collection and storage practices."
                )

                guidance_count += 1

            if eggs == 0:

                st.info(
                    "No eggs were recorded for this date. "
                    "If this is an egg-producing flock, check whether "
                    "production data has been entered correctly."
                )

                guidance_count += 1

            if feed == 0:

                st.info(
                    "No feed consumption was recorded for this date. "
                    "Confirm whether feed data is missing."
                )

                guidance_count += 1

            if water == 0:

                st.info(
                    "No water consumption was recorded for this date. "
                    "Confirm whether water data is missing."
                )

                guidance_count += 1

            if guidance_count == 0:

                st.success(
                    "No issues were identified by these basic checks "
                    "in the latest saved record. Continue monitoring."
                )

    # --------------------------------------------------
    # 2. PREPARE FARM DATA FOR GEMINI
    # --------------------------------------------------

    farm_context = []

    farm_context.append("FLOCKWISE FARM RECORDS")

    for flock_id, flock in flock_lookup.items():

        farm_context.append(
            f"\nFlock: {display_name(flock)}"
        )

        farm_context.append(
            f"Production Type: "
            f"{value(flock, 'production_type', 'Unknown')}"
        )

        farm_context.append(
            f"Initial Population: "
            f"{value(flock, 'initial_population', 0)}"
        )

        farm_records = [
            record for record in records
            if str(value(record, "flock_id")) == flock_id
        ]

        farm_records.sort(
            key=lambda record: str(
                value(record, "record_date", "")
            ),
            reverse=True
        )

        for record in farm_records[:12]:

            farm_context.append(
                f"""
Date: {value(record, 'record_date', 'Unknown')}
Mortality: {value(record, 'mortality', 0)}
Culling: {value(record, 'culling', 0)}
Feed (kg): {value(record, 'feed_kg', 0)}
Water (litres): {value(record, 'water_liters', 0)}
Eggs Collected: {value(record, 'eggs_collected', 0)}
Cracked Eggs: {value(record, 'cracked_eggs', 0)}
Health Observations: {value(record, 'health_observations', 'None recorded')}
Vaccination/Medication: {value(record, 'vaccination_medication', 'None recorded')}
"""
            )

    farm_context_text = "\n".join(farm_context)

    # --------------------------------------------------
    # 3. GEMINI AI CHAT ASSISTANT
    # --------------------------------------------------

    st.divider()

    st.subheader("Ask FlockWise AI")

    st.write(
        "Ask questions about your recorded farm activities, "
        "flock performance, mortality, egg production, feed "
        "consumption or health observations."
    )

    if "flockwise_chat_history" not in st.session_state:

        st.session_state.flockwise_chat_history = []

    # Display previous conversation.

    for message in st.session_state.flockwise_chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask a question about your farm records..."
    )

    if user_question:

        st.session_state.flockwise_chat_history.append(
            {
                "role": "user",
                "content": user_question
            }
        )

        with st.chat_message("user"):
            st.markdown(user_question)

        api_key = st.secrets.get("GEMINI_API_KEY")

        if not api_key:

            st.error(
                "Gemini API key was not found. "
                "Check your .streamlit/secrets.toml file."
            )

        else:

            try:

                client = genai.Client(api_key=api_key)

                conversation_context = "\n".join(
                    [
                        f"{message['role']}: {message['content']}"
                        for message in
                        st.session_state.flockwise_chat_history[-12:]
                    ]
                )

                prompt = f"""
You are FlockWise AI, a poultry farm management assistant.

Your job is to help poultry farmers understand their
recorded farm data and make informed management decisions.

IMPORTANT RULES:

1. Use the supplied farm records as your primary source.
2. Never invent farm figures or events.
3. Clearly identify information that has not been recorded.
4. Distinguish recorded facts from possible explanations.
5. Give practical and concise management guidance.
6. Do not diagnose diseases or prescribe medication.
7. Recommend a qualified poultry veterinarian for
   disease and treatment decisions.
8. Do not claim to modify or save farm records.

FARM RECORDS:

{farm_context_text}

RECENT CONVERSATION:

{conversation_context}

CURRENT QUESTION:

{user_question}

Give a clear, helpful and professional answer.
"""

                # Generate response with temporary-error retries.

                with st.chat_message("assistant"):

                    with st.spinner(
                        "FlockWise AI is analysing your question..."
                    ):

                        answer = None

                        for attempt in range(3):

                            try:

                                response = client.models.generate_content(
                                    model="gemini-3.8-flash",
                                    contents=prompt
                                )

                                answer = response.text

                                if not answer:

                                    answer = (
                                        "I couldn't generate a response. "
                                        "Please try asking your question again."
                                    )

                                break

                            except Exception as error:

                                error_text = str(error).upper()

                                if (
                                    "503" in error_text
                                    or "UNAVAILABLE" in error_text
                                    or "502" in error_text
                                    or "504" in error_text
                                ):

                                    if attempt < 2:

                                        time.sleep(
                                            2 ** (attempt + 1)
                                        )

                                    else:

                                        answer = (
                                            "Gemini is temporarily "
                                            "experiencing high demand. "
                                            "Please try again shortly. "
                                            "Your farm records remain saved."
                                        )

                                else:
                                    raise

                    st.markdown(answer)

                st.session_state.flockwise_chat_history.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except Exception as error:

                st.error(
                    f"Gemini could not process your request: {error}"
                )

    # --------------------------------------------------
    # 4. VETERINARY DISCLAIMER
    # --------------------------------------------------

    st.caption(
        "FlockWise AI provides data-based guidance, not veterinary "
        "diagnosis or treatment. Always consult a qualified poultry "
        "health professional for disease and medication decisions."
    )

# =========================================================
# PAGE ROUTING
# =========================================================

current_page = st.session_state.current_page

try:

    if current_page == "Dashboard":
        render_dashboard()

    elif current_page == "Farm Management":
        render_farms()

    elif current_page == "Flock Management":
        render_flocks()

    elif current_page == "Records":
        render_records()

    elif current_page == "Analytics":
        render_analytics()

    elif current_page == "AI Assistant":
        render_ai_assistant()

    else:
        st.session_state.current_page = "Dashboard"
        st.rerun()

except Exception as error:

    st.error("This page encountered an error.")
    st.exception(error)
