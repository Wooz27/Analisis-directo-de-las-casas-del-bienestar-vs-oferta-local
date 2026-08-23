import streamlit as st

from componentes.linea_tiempo import render as render_linea_tiempo
from graficas.chart import grafica_avance, grafica_municipios


def render(datos):
    nacional = datos["bienestar"]["nacional"]
    yucatan = datos["bienestar"]["yucatan"]
    

    st.markdown("## 2. ¿Y cómo va el programa de verdad?")

    st.markdown(f"""
    El programa prometió 1.8 millones de casas para el sexenio. En junio de 2026
    se había avanzado {nacional['avance_porcentaje_jun2026']}%, y estados como CDMX,
    Estado de México y Jalisco van por debajo del 10%.

    En Yucatán el número se ve mejor ({yucatan['avance_meta_porcentaje']}% de su meta
    estatal), pero mide viviendas proyectadas, no casas entregadas. La diferencia
    importa: una vivienda proyectada todavía no tiene fecha cierta de entrega.
    """)

    st.altair_chart(grafica_avance(datos), width="stretch")
    st.caption("Fuente: Sedatu (junio 2026) y Gobierno de Yucatán.")

    st.altair_chart(grafica_municipios(datos), width="stretch")
    st.caption(
        f"Fuente: Tus Buenas Noticias (3 de diciembre de 2025) y Por Esto! "
        f"(25 de noviembre de 2025). {yucatan['en_construccion']:,} viviendas en "
        f"construcción en Yucatán, con una inversión de "
        f"\\${yucatan['inversion_millones']:,} millones."
    )

    st.warning(
        "**Lo que pasa en Tizimín.** Al corte de agosto de 2026 no se ha entregado "
        "ninguna casa del Bienestar en el municipio. La primera entrega del estado "
        "fue en Mérida, el 28 de enero de 2026. En Tizimín la obra apenas empezó en "
        "febrero de 2026, en la zona Oriente junto al Periférico. "
        
    )

    st.divider()
    render_linea_tiempo(datos)
