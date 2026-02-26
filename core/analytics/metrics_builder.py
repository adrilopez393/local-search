"""
metrics_builder.py
------------------
Toda la lógica de transformación de datos y construcción de figuras Plotly.
Las páginas de Streamlit solo llaman a estas funciones y renderizan el resultado.
"""

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots


# ── Constantes de colores corporativos ───────────────────────────────────────

COLORS = {
    "maps":    "#4285F4",   # Azul Google Maps
    "search":  "#34A853",   # Verde Search
    "clicks":  "#FBBC04",   # Amarillo CTA
    "calls":   "#EA4335",   # Rojo llamadas
    "dirs":    "#9C27B0",   # Morado direcciones
}


# ── Transformaciones de datos ─────────────────────────────────────────────────

def compute_totals(df: pd.DataFrame) -> dict:
    """
    Recibe el DataFrame de métricas diarias y devuelve un dict
    con los totales del período seleccionado.
    """
    return {
        "impressions_total": int(
            df[["impressions_desktop_maps", "impressions_desktop_search",
                "impressions_mobile_maps", "impressions_mobile_search"]].sum().sum()
        ),
        "website_clicks":    int(df["website_clicks"].sum()),
        "call_clicks":       int(df["call_clicks"].sum()),
        "direction_requests": int(df["direction_requests"].sum()),
    }


def compute_period_delta(df_current: pd.DataFrame, df_previous: pd.DataFrame) -> dict:
    """
    Calcula el delta porcentual entre el período actual y el anterior.
    Útil para st.metric con el parámetro delta.
    """
    current  = compute_totals(df_current)
    previous = compute_totals(df_previous)
    deltas = {}
    for key in current:
        prev_val = previous.get(key, 0)
        if prev_val > 0:
            deltas[key] = round((current[key] - prev_val) / prev_val * 100, 1)
        else:
            deltas[key] = None
    return deltas


# ── Figuras Plotly ────────────────────────────────────────────────────────────

def build_impressions_timeline(df: pd.DataFrame) -> go.Figure:
    """
    Gráfico de líneas: impresiones diarias desglosadas por canal.
    """
    fig = go.Figure()

    channels = [
        ("impressions_mobile_maps",    "Maps móvil",    COLORS["maps"],   "dot"),
        ("impressions_desktop_maps",   "Maps escritorio", COLORS["maps"],  "solid"),
        ("impressions_mobile_search",  "Search móvil",  COLORS["search"], "dot"),
        ("impressions_desktop_search", "Search escritorio", COLORS["search"], "solid"),
    ]

    for col, label, color, dash in channels:
        if col in df.columns:
            fig.add_trace(go.Scatter(
                x=df["date"], y=df[col],
                name=label,
                mode="lines",
                line=dict(color=color, dash=dash, width=2),
                hovertemplate="%{y:,.0f}<extra>" + label + "</extra>",
            ))

    fig.update_layout(
        title="Impresiones por canal",
        xaxis_title=None,
        yaxis_title="Impresiones",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hovermode="x unified",
        template="plotly_white",
        height=360,
    )
    return fig


def build_interactions_bar(df: pd.DataFrame) -> go.Figure:
    """
    Gráfico de barras apiladas: interacciones diarias (clicks web, llamadas, direcciones).
    """
    fig = go.Figure()

    interactions = [
        ("website_clicks",    "Clics web",      COLORS["clicks"]),
        ("call_clicks",       "Llamadas",        COLORS["calls"]),
        ("direction_requests","Direcciones",     COLORS["dirs"]),
    ]

    for col, label, color in interactions:
        if col in df.columns:
            fig.add_trace(go.Bar(
                x=df["date"], y=df[col],
                name=label,
                marker_color=color,
                hovertemplate="%{y:,.0f}<extra>" + label + "</extra>",
            ))

    fig.update_layout(
        title="Interacciones diarias",
        barmode="stack",
        xaxis_title=None,
        yaxis_title="Interacciones",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hovermode="x unified",
        template="plotly_white",
        height=360,
    )
    return fig


def build_impressions_donut(df: pd.DataFrame) -> go.Figure:
    """
    Donut: distribución de impresiones por canal (Maps vs Search, móvil vs escritorio).
    """
    labels = ["Maps móvil", "Maps escritorio", "Search móvil", "Search escritorio"]
    values = [
        int(df["impressions_mobile_maps"].sum()),
        int(df["impressions_desktop_maps"].sum()),
        int(df["impressions_mobile_search"].sum()),
        int(df["impressions_desktop_search"].sum()),
    ]
    colors = [COLORS["maps"], COLORS["maps"], COLORS["search"], COLORS["search"]]

    fig = go.Figure(go.Pie(
        labels=labels,
        values=values,
        hole=0.55,
        marker_colors=colors,
        textinfo="percent+label",
        hovertemplate="%{label}: %{value:,.0f}<extra></extra>",
    ))
    fig.update_layout(
        title="Distribución de impresiones",
        template="plotly_white",
        height=320,
        showlegend=False,
    )
    return fig


def build_rating_histogram(reviews_df: pd.DataFrame) -> go.Figure:
    """
    Histograma de distribución de ratings (1 a 5 estrellas).
    """
    counts = reviews_df["rating"].value_counts().sort_index()
    colors_rating = ["#EA4335", "#FF7043", "#FBBC04", "#8BC34A", "#34A853"]

    fig = go.Figure(go.Bar(
        x=[f"{i} ★" for i in counts.index],
        y=counts.values,
        marker_color=[colors_rating[i - 1] for i in counts.index],
        hovertemplate="%{y} reseñas<extra></extra>",
    ))
    fig.update_layout(
        title="Distribución de valoraciones",
        xaxis_title=None,
        yaxis_title="Reseñas",
        template="plotly_white",
        height=300,
    )
    return fig
