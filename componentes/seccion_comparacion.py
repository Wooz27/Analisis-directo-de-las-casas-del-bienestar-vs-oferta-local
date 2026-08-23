import pandas as pd
import streamlit as st

from calculos.simulador import calcular_granbosques
from util import fmt_moneda


def render(datos, resultado_bienestar):
    gb = datos["granbosques"]
    simulador = datos["simulador"]

    st.markdown("## 5. Lado a lado: qué pagas de verdad a 30 años")

    st.markdown("""
    Para comparar de forma justa, la casa del Bienestar se mide contra un lote en
    Gran Bosques más la construcción encima. Ajusta los metros y el costo de
    construcción:
    """)

    izquierda, derecha = st.columns(2)
    with izquierda:
        metros = st.slider(
            "Metros cuadrados a construir",
            min_value=40, max_value=150,
            value=simulador["metros_cuadrados_construccion_defecto"], step=5,
        )
    with derecha:
        costo_m2 = st.slider(
            "Costo de construcción por m² (MXN)",
            min_value=simulador["costo_construccion_m2_minimo"],
            max_value=simulador["costo_construccion_m2_maximo"],
            value=simulador["costo_construccion_m2_defecto"], step=250,
        )

    resultado_gb = calcular_granbosques(metros, costo_m2, datos)

    c1, c2 = st.columns(2)
    c1.metric("Lote 160 m² (total)", fmt_moneda(resultado_gb["total_lote"]), border=True)
    c2.metric("Construcción estimada", fmt_moneda(resultado_gb["costo_construccion"]),
            border=True)
    c3, _ = st.columns(2)
    c3.metric("Inversión total", fmt_moneda(resultado_gb["total_general"]), border=True)

    st.markdown("### Tabla comparativa")
    OFERTA_LOCAL = "Oferta local (Gran Bosques)"
    tabla = pd.DataFrame([
        {"Concepto": "Precio",
        "Casa del Bienestar": "$500,000–600,000 (costo de la vivienda)",
        OFERTA_LOCAL: f"{fmt_moneda(gb['precio_desde'])} por lote de {gb['lote_m2']} m²"},
        {"Concepto": "Forma de pago",
        "Casa del Bienestar": "30% del ingreso, hasta 30 años + comisiones",
        OFERTA_LOCAL: f"{fmt_moneda(gb['enganche'])} enganche + {fmt_moneda(gb['mensualidad'])} fijos x {gb['meses']} meses"},
        {"Concepto": "¿Cuándo es tuyo?",
        "Casa del Bienestar": "Al terminarse la obra y ganarle al sorteo",
        OFERTA_LOCAL: "Al escriturar: inmediato"},
        {"Concepto": "Ubicación",
        "Casa del Bienestar": "La elige el programa (Tizimín: zona Oriente, junto al Periférico)",
        OFERTA_LOCAL: "Zona Norte, en crecimiento"},
        {"Concepto": "¿Construyes a tu medida?",
        "Casa del Bienestar": "Prototipo fijo de ~60 m² (mayormente vertical)",
        OFERTA_LOCAL: "Sí: diseño, tamaño y tiempo a tu elección"},
        {"Concepto": "¿Puedes disponer de la propiedad?",
        "Casa del Bienestar": "No: no puedes vender, rentar ni usarla como negocio mientras dure el convenio",
        OFERTA_LOCAL: "Sí: puedes venderla, rentarla o usarla para negocio"},
        {"Concepto": "Restricciones",
        "Casa del Bienestar": "Vivienda personal y permanente; cambios limitados 10 años; exclusión 5 años",
        OFERTA_LOCAL: "Tramitar tu permiso de construcción"},
        {"Concepto": "Estado en Tizimín (ago-2026)",
        "Casa del Bienestar": "Obra en marcha; 0 casas entregadas",
        OFERTA_LOCAL: "En venta desde enero de 2026"},
        {"Concepto": "Ingreso requerido",
        "Casa del Bienestar": "Hasta 2 salarios mínimos (5 UMA)",
        OFERTA_LOCAL: "Sin tope"},
    ])
    st.dataframe(tabla, hide_index=True, width="stretch")

    st.success(
        "**La diferencia clave para un apuro:** Con la oferta local el lote es tuyo "
        "desde la escritura: lo puedes vender, rentar o usar como negocio si lo "
        "necesitas. Con la Casa del Bienestar no puedes disponer de ella así: está "
        "pensada solo para habitarla tú, de forma personal y permanente."
    )
