
import streamlit as st


def apply_custom_css():
    st.markdown("""
    <style>
    :root {
        --forest: #174D32;
        --ivory: #F4F1E5;
        --lime: #A4DC45;
        --charcoal: #293D2D;
        --white: #FFFFFF;
    }

    /* Application background */
    .stApp {
        background-color: var(--ivory);
        color: var(--charcoal);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stToolbar"] {
        right: 1rem;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: var(--forest);
        border-right: none;
    }

    section[data-testid="stSidebar"] > div {
        background-color: var(--forest);
    }

    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label {
        color: var(--white);
    }

    .sidebar-brand {
        color: var(--white);
        font-size: 1.8rem;
        font-weight: 800;
        text-align: center;
        margin-top: 0.5rem;
        margin-bottom: 0.2rem;
    }

    .sidebar-tagline {
        color: var(--lime);
        text-align: center;
        font-size: 0.85rem;
        margin-bottom: 2rem;
    }

    /* Sidebar navigation buttons */
    section[data-testid="stSidebar"] .stButton > button {
        width: 100%;
        min-height: 3rem;
        background-color: transparent !important;
        color: var(--white) !important;
        border: 1px solid rgba(255,255,255,0.12) !important;
        border-radius: 10px !important;
        text-align: left !important;
        padding: 0.65rem 1rem !important;
        font-size: 0.96rem !important;
        font-weight: 600 !important;
        box-shadow: none !important;
        transition: all 0.2s ease;
    }

    section[data-testid="stSidebar"] .stButton > button:hover {
        background-color: rgba(255,255,255,0.12) !important;
        border-color: var(--lime) !important;
        color: var(--lime) !important;
    }

    section[data-testid="stSidebar"] .stButton > button:focus {
        border-color: var(--lime) !important;
        box-shadow: 0 0 0 2px rgba(164,220,69,0.25) !important;
    }

    /* Main content spacing */
    .block-container {
        max-width: 1440px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Typography */
    h1, h2, h3, h4 {
        color: var(--forest) !important;
        font-weight: 750;
    }

    p, li, label {
        color: var(--charcoal);
    }

    /* Hero */
    .hero-section {
        background: linear-gradient(120deg, #FFFFFF 0%, #F4F1E5 100%);
        border-radius: 22px;
        padding: 2.5rem;
        border: 1px solid rgba(23,77,50,0.08);
        box-shadow: 0 8px 28px rgba(41,61,45,0.08);
        margin-bottom: 2rem;
    }

    .hero-eyebrow {
        color: #56812F;
        font-weight: 750;
        font-size: 0.85rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }

    .hero-title {
        color: var(--forest);
        font-size: clamp(2.1rem, 4vw, 3.4rem);
        font-weight: 850;
        line-height: 1.12;
        margin: 0.7rem 0;
    }

    .hero-description {
        color: var(--charcoal);
        font-size: 1.05rem;
        line-height: 1.8;
    }

    .hero-tagline {
        color: var(--forest);
        font-size: 1.05rem;
        font-weight: 750;
        margin-top: 1rem;
    }

    /* Cards */
    .feature-card,
    .workflow-step,
    .benefit-card {
        background: var(--white);
        border: 1px solid rgba(23,77,50,0.08);
        border-radius: 16px;
        padding: 1.35rem;
        box-shadow: 0 5px 18px rgba(41,61,45,0.06);
        height: 100%;
    }

    .feature-card {
        border-left: 4px solid var(--lime);
    }

    .workflow-step {
        text-align: center;
    }

    .workflow-icon {
        font-size: 2.2rem;
        margin-bottom: 0.7rem;
    }

    .step-number {
        display: inline-flex;
        width: 34px;
        height: 34px;
        align-items: center;
        justify-content: center;
        background: var(--lime);
        color: var(--forest);
        border-radius: 50%;
        font-weight: 800;
        margin-bottom: 0.8rem;
    }

    .workflow-step h3,
    .benefit-card h4 {
        color: var(--forest);
        font-size: 1.05rem;
        margin-bottom: 0.5rem;
    }

    .workflow-step p,
    .benefit-card p {
        color: #526257;
        font-size: 0.9rem;
        line-height: 1.6;
    }

    .benefit-icon {
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
    }

    /* Buttons */
    .stButton > button,
    .stFormSubmitButton > button {
        border-radius: 10px !important;
        min-height: 2.8rem;
        font-weight: 650 !important;
        transition: all 0.2s ease;
    }

    .stButton > button[kind="primary"],
    .stFormSubmitButton > button[kind="primary"] {
        background-color: var(--lime) !important;
        color: var(--forest) !important;
        border: 1px solid var(--lime) !important;
    }

    .stButton > button[kind="primary"]:hover,
    .stFormSubmitButton > button[kind="primary"]:hover {
        background-color: #91C936 !important;
        border-color: #91C936 !important;
    }

    /* Inputs */
    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input,
    .stDateInput input,
    .stSelectbox [data-baseweb="select"] {
        background-color: #FFFFFF !important;
        color: var(--charcoal) !important;
        border-radius: 9px !important;
    }

    /* Section headings */
    .section-heading {
        color: var(--forest);
        font-size: 1.65rem;
        font-weight: 800;
        margin: 2rem 0 0.3rem;
    }

    .section-description {
        color: #657268;
        margin-bottom: 1.2rem;
    }

    /* Responsive layout */
    @media (max-width: 768px) {
        .block-container {
            padding: 1rem;
        }

        .hero-section {
            padding: 1.3rem;
        }

        .hero-title {
            font-size: 2rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)
