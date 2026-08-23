import streamlit as st

from componentes.seccion_avance import render as render_avance
from componentes.seccion_bienestar import render as render_bienestar
from componentes.seccion_comparacion import render as render_comparacion
from componentes.seccion_oferta import render as render_oferta
from componentes.seccion_referencias import render as render_referencias
from componentes.seccion_restricciones import render as render_restricciones
from util import cargar_datos, fmt_moneda

st.set_page_config(
    page_title="Tu casa en Tizimín: Bienestar vs oferta local",
    page_icon="assets/icono.svg",
    layout="centered",
)

datos = cargar_datos()
bienestar = datos["bienestar"]
granbosques = datos["granbosques"]

st.title("Tu casa en Tizimín: Casas del Bienestar vs la oferta local")
st.markdown(f"""
Hay dos caminos para tener un techo propio en Tizimín. El programa federal
**Casas del Bienestar** proyecta {bienestar["estado_tizimin"]["casas_proyectadas"]}
viviendas en el municipio.""")
st.markdown(f""" 

Y la **oferta local**: lotes de
{granbosques["lote_m2"]} m² en **Gran Bosques** (Zona Norte), desde
**{fmt_moneda(granbosques["precio_desde"])}**, con escrituración incluida.

El precio es una cosa y lo que firmas es otra. Aquí están los números de los
dos, todos verificables.
""")

st.divider()
resultado_bienestar = render_bienestar(datos)
st.divider()
render_avance(datos)
st.divider()
render_restricciones(datos)
st.divider()
render_oferta(datos)
st.divider()
render_comparacion(datos, resultado_bienestar)
st.divider()
render_referencias(datos)
