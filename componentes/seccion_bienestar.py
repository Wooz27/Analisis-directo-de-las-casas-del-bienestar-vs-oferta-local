import streamlit as st

from calculos.simulador import calcular_bienestar
from graficas.chart import grafica_tabulador
from util import fmt_moneda


def render(datos):
    st.markdown("## 1. La Casa del Bienestar")

    st.markdown("""
    La casa tiene un costo que fija el  DOF en $500,000 como referencia. El gobierno
    cubre la mayor parte como subsidio, pero tú pagas una parte: el 30% de tu ingreso
    familiar, cada mes, el tiempo de pago se puede extender hasta 30 años.

    Lo que no alcanzas a pagar en esos 30 años es el subsidio de verdad. Y 
    lo que conviene entender es a más ingreso, menos subsidio. Prueba tu caso con
    los controles:
    """)

    izquierda, derecha = st.columns([1, 1.4])
    with izquierda:
        ingreso_mensual = st.slider(
            "Ingreso mensual familiar (MXN)",
            min_value=2000, max_value=16728, value=8000, step=100,
        )
        costos = datos["bienestar"]["costos"]
        costo_vivienda = st.select_slider(
            "Costo de la vivienda (MXN)",
            options=costos["opciones_costo_vivienda"],
            value=costos["costo_referencia_dof"],
        )
    with derecha:
        st.caption(
            "Solo califica quien gana hasta 2 salarios mínimos. El DOF usa "
            "\\$500,000 como referencia, y los reportes para Yucatán ubican el "
            "precio entre \\$500,000 y \\$600,000."
        )

    resultado = calcular_bienestar(ingreso_mensual, costo_vivienda, datos)

    c1, c2 = st.columns(2)
    c1.metric("Tu mensualidad (30% del ingreso)", fmt_moneda(resultado["mensualidad"]),
            border=True)
    c2.metric(f"Subsidio real ({resultado['subsidio_pct']:.0f}% de la casa)",
            fmt_moneda(resultado["subsidio"]), border=True)
    c3, c4 = st.columns(2)
    c3.metric("Años para liquidar", f"{resultado['plazo_meses'] / 12:.1f}", border=True)
    c4.metric("Costo de la vivienda", fmt_moneda(costo_vivienda), border=True)

    st.markdown("### La tabla oficial de subsidios")
    st.altair_chart(grafica_tabulador(datos), width="stretch")
    st.caption(
        "Fuente: Anexo 10 de las Reglas de Operación 2026 (DOF), con costo "
        "referencial de \\$500,000. Los tramos de \\$1,000 a \\$3,000 coinciden con "
        "la tabla oficial; el resto se calcula con la fórmula del programa."
    )

    st.warning(
        "**Dos cosas que no salen en los anuncios.** La Financiera para el "
        "Bienestar suma comisiones por encima de la mensualidad, y aparecen en su "
        "tabla de pagos. Y si dejas de pagar, tienes 7 días hábiles para ponerte al "
        "corriente; si no, el gobierno te devuelve la casa."
    )
