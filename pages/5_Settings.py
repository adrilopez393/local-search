import streamlit as st
from core.db.connection import test_connection

st.title("⚙️ Ajustes")
st.caption("Gestión de clientes, proyectos y conexiones con Google Business Profile.")

# ── Estado de la base de datos ────────────────────────────────────────────────

st.subheader("Estado del sistema")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Base de datos**")
    if st.button("Comprobar conexión DB"):
        ok = test_connection()
        if ok:
            st.success("Conexión establecida correctamente.")
        else:
            st.error("No se pudo conectar. Revisa secrets.toml.")

with col2:
    st.markdown("**Google Business Profile**")
    st.caption("Fase 2: Configuración OAuth disponible próximamente.")

st.divider()

# ── Gestión de clientes ───────────────────────────────────────────────────────

st.subheader("Clientes")
st.caption("Fase 1: gestión de clientes disponible próximamente.")

st.divider()

# ── Gestión de proyectos ──────────────────────────────────────────────────────

st.subheader("Proyectos GBP")
st.caption("Fase 2: conexión OAuth con Google disponible próximamente.")
