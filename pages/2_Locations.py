import streamlit as st

st.title("📍 Ubicaciones")
st.caption("Fichas de Google Business Profile asociadas al proyecto activo.")

st.info("Conecta un proyecto GBP en Ajustes para listar las ubicaciones.", icon="👈")

# ── Tabla placeholder ─────────────────────────────────────────────────────────

st.subheader("Fichas del proyecto")

placeholder_data = {
    "Nombre":       ["—", "—"],
    "Dirección":    ["—", "—"],
    "Categoría":    ["—", "—"],
    "Verificada":   ["—", "—"],
    "Última sync":  ["—", "—"],
}

st.dataframe(placeholder_data, use_container_width=True)
