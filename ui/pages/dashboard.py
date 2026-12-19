
import streamlit as st


def render_dashboard():
    """Render the FlockWise introductory dashboard."""

    # Hero heading
    st.markdown("""
        <div class="hero-section">
            <div class="hero-eyebrow">POULTRY FARM MANAGEMENT, SIMPLIFIED</div>
            <div class="hero-title">Welcome to FlockWise!</div>
            <div class="hero-tagline">
                Smarter Decisions. Healthier Flocks. Greater Productivity.
            </div>
            <div class="hero-description">
                Your poultry farm management companion. Organise farm information,
                manage your flocks and build a clearer picture of your farm
                operations, all in one place.
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Hero image and introduction
    col1, col2 = st.columns([1.15, 0.85], gap="large")

    with col1:
        st.markdown("### Transform Your Poultry Farm Management")

        st.write(
            "From registering your farm to managing individual flocks, "
            "FlockWise helps you organise essential poultry management "
            "information and make more informed operational decisions."
        )

        st.write(
            "Whether you manage a small poultry operation or a commercial "
            "farm, keep your farm information organised and accessible."
        )

        button_col1, button_col2 = st.columns(2)

        with button_col1:
            if st.button(
                "Explore Farms →",
                key="dashboard_explore_farms",
                type="primary",
                use_container_width=True
            ):
                st.session_state.current_page = "Farm Management"
                st.rerun()

        with button_col2:
            if st.button(
                "Learn More",
                key="dashboard_learn_more",
                use_container_width=True
            ):
                st.session_state.current_page = "Flock Management"
                st.rerun()

    with col2:
        st.markdown("""
            <div class="feature-card" style="
                min-height: 280px;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                text-align: center;
                background: #E9EEDC;
            ">
                <div style="font-size: 4rem;">🐔</div>
                <h3>Your Farm. Your Flocks. One Place.</h3>
                <p>Organised poultry management starts here.</p>
            </div>
        """, unsafe_allow_html=True)

    # Workflow
    st.markdown("---")
    st.markdown(
        '<div class="section-heading">How FlockWise Helps You</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">'
        'Four simple steps to organise your poultry farm.'
        '</div>',
        unsafe_allow_html=True
    )

    workflow = [
        (
            "1",
            "🏡",
            "Register Your Farm",
            "Add your farm details and location to get started."
        ),
        (
            "2",
            "🐔",
            "Manage Your Flocks",
            "Create and manage poultry flocks on your farm."
        ),
        (
            "3",
            "📝",
            "Record Daily Data",
            "Keep track of production, feeding and health information."
        ),
        (
            "4",
            "📈",
            "Get Insights",
            "Use organised farm information to support better decisions."
        )
    ]

    columns = st.columns(4, gap="medium")

    for column, (number, icon, title, description) in zip(columns, workflow):
        with column:
            st.markdown(f"""
                <div class="workflow-step">
                    <div class="step-number">{number}</div>
                    <div class="workflow-icon">{icon}</div>
                    <h3>{title}</h3>
                    <p>{description}</p>
                </div>
            """, unsafe_allow_html=True)

    # Benefits
    st.markdown("---")
    st.markdown(
        '<div class="section-heading">Why Choose FlockWise?</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">'
        'Everything you need to bring more structure to poultry farm management.'
        '</div>',
        unsafe_allow_html=True
    )

    benefits = [
        ("📋", "Better Farm Organisation",
         "Keep important farm information organised and accessible."),
        ("🐣", "Improved Flock Management",
         "Manage flock details and monitor their status."),
        ("💡", "Data-Informed Decisions",
         "Use recorded farm information to make informed decisions."),
        ("⚙️", "More Efficient Operations",
         "Bring essential poultry management information together.")
    ]

    benefit_columns = st.columns(4, gap="medium")

    for column, (icon, title, description) in zip(benefit_columns, benefits):
        with column:
            st.markdown(f"""
                <div class="benefit-card">
                    <div class="benefit-icon">{icon}</div>
                    <h4>{title}</h4>
                    <p>{description}</p>
                </div>
            """, unsafe_allow_html=True)
