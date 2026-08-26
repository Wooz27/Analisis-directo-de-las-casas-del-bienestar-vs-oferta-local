import streamlit as st

from util import fmt_moneda


def render(datos):
    gb = datos["granbosques"]

    st.markdown("## 4. La oferta local")

    st.markdown(f"""
    En la zona Norte de Tizimín ya se venden lotes, sin esperar al programa.
    {gb['nombre']} cubre {gb['hectareas']} hectáreas. La primera fase tiene
    {gb['lotes_fase1']} lotes, {gb['area_verde_porcentaje']}% son áreas verdes y
    {gb['vialidades_porcentaje']}% son calles. El expediente lo revisa la
    Secretaría de Desarrollo Sustentable (SDS) del estado.
    """)

    m1, m2 = st.columns(2)
    m1.metric("Lote 160 m²", fmt_moneda(gb["precio_desde"]), border=True)
    m2.metric("Precio por m²", fmt_moneda(gb["precio_por_m2"]), border=True)
    m3, m4 = st.columns(2)
    m3.metric("Enganche", fmt_moneda(gb["enganche"]), border=True)
    m4.metric("Mensualidad", f"{fmt_moneda(gb['mensualidad'])} x {gb['meses']} meses",
            border=True)
    m5, _ = st.columns(2)
    m5.metric("Áreas verdes", f"{gb['area_verde_porcentaje']}%", border=True)

    st.markdown("### Lo que incluye el desarrollo")
    for servicio in gb["servicios_incluidos"]:
        st.info(servicio)

    st.markdown("### ¿Y por qué esta oferta y no otra?")
    st.markdown("Estas son las razones que pesaron a la hora de elegir:")
    for numero, razon in enumerate(gb["razones_eleccion"], start=1):
        fuente = f" *(Fuente {razon['fuente']})*" if razon.get("fuente") else ""
        st.markdown(f"**{numero}.** {razon['titulo']}. {razon['detalle']}{fuente}")

    st.info(
        f"**¿Quién está detrás?** {gb['promotor']}. El terreno pertenece al grupo "
        f"desde {gb['terreno_comprado_en']}. Es un exalcalde de la ciudad, una persona "
        f"conocida en Tizimín, no un promotor foráneo."
    )

    st.markdown("### Lo que conviene tomar en cuenta")
    for punto in gb["contras_suaves"]:
        st.markdown(f"- {punto['titulo']}. {punto['detalle']}")
