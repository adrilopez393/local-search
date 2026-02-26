import streamlit as st

st.title("🔍 Auditoria de perfiles")
st.caption("Health check automatizado: NAP, categorías, fotos, atributos y más.")

st.info("Conecta un proyecto GBP en Ajustes para ejecutar la auditoría.", icon="👈")

# ── Checklist placeholder ─────────────────────────────────────────────────────

st.subheader("Checklist de optimización")

checks = [
    ("Nombre del negocio",    "Pendiente"),
    ("Categoría primaria",    "Pendiente"),
    ("Dirección verificada",  "Pendiente"),
    ("Teléfono",              "Pendiente"),
    ("Sitio web con UTM",     "Pendiente"),
    ("Fotos recientes",       "Pendiente"),
    ("Descripción",           "Pendiente"),
    ("Horarios completos",    "Pendiente"),
    ("Atributos del sector",  "Pendiente"),
]

for item, status in checks:
    col1, col2 = st.columns([4, 1])
    col1.write(f"◻ {item}")
    col2.caption(status)
