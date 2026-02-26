import streamlit as st

st.title("📊 Dashboard")
st.caption("Resumen de rendimiento de todas las ubicaciones del proyecto seleccionado.")

st.info("Selecciona un cliente y proyecto en la barra lateral para ver los datos.", icon="👈")

# ── Placeholder KPIs ──────────────────────────────────────────────────────────

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Impresiones", "—", help="Total de impresiones en Maps + Search")
with col2:
    st.metric("Clics al sitio", "—", help="Clics hacia el sitio web")
with col3:
    st.metric("Llamadas", "—", help="Llamadas directas desde el perfil")
with col4:
    st.metric("Direcciones", "—", help="Solicitudes de cómo llegar")

st.divider()

col_left, col_right = st.columns([2, 1])
with col_left:
    st.subheader("Impresiones por canal")
    st.caption("Disponible tras conectar un proyecto GBP.")
with col_right:
    st.subheader("Distribución")
    st.caption("Disponible tras conectar un proyecto GBP.")

st.divider()
st.subheader("Interacciones diarias")
st.caption("Disponible tras conectar un proyecto GBP.")
