import streamlit as st
from core.db.connection import test_connection

st.set_page_config(
    page_title="Local Analyser",
    page_icon="📍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Navegación multi-página ───────────────────────────────────────────────────

pages = {
    "Principal": [
        st.Page("pages/1_Dashboard.py",  title="Dashboard",    icon="📊"),
        st.Page("pages/2_Locations.py",  title="Ubicaciones",  icon="📍"),
    ],
    "Gestion": [
        st.Page("pages/3_Reviews.py",    title="Reseñas",      icon="⭐"),
        st.Page("pages/4_Audit.py",      title="Auditoria",    icon="🔍"),
    ],
    "Configuracion": [
        st.Page("pages/5_Settings.py",   title="Ajustes",      icon="⚙️"),
    ],
}

# ── Estado de sesión inicial ──────────────────────────────────────────────────

if "current_client_id" not in st.session_state:
    st.session_state.current_client_id = None

if "current_project_id" not in st.session_state:
    st.session_state.current_project_id = None

if "db_ok" not in st.session_state:
    st.session_state.db_ok = test_connection()

# ── Sidebar: selector de cliente/proyecto ────────────────────────────────────

with st.sidebar:
    st.image("https://via.placeholder.com/200x60?text=Local+Analyser", width=200)
    st.divider()

    if not st.session_state.db_ok:
        st.error("Sin conexión a la base de datos")
    else:
        st.success("DB conectada", icon="✅")

    st.divider()
    st.caption("v0.1.0 — Fase 1")

# ── Run ───────────────────────────────────────────────────────────────────────

pg = st.navigation(pages)
pg.run()
