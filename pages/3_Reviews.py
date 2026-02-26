import streamlit as st

st.title("⭐ Reseñas")
st.caption("Gestión y seguimiento de reseñas de Google Business Profile.")

st.info("Conecta un proyecto GBP en Ajustes para ver las reseñas.", icon="👈")

# ── KPIs placeholder ──────────────────────────────────────────────────────────

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Valoración media", "—")
with col2:
    st.metric("Total reseñas", "—")
with col3:
    st.metric("Tasa de respuesta", "—")

st.divider()
st.subheader("Últimas reseñas")
st.caption("Disponible tras conectar un proyecto GBP.")
