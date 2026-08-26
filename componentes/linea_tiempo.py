import streamlit as st

MESES = {
    1: "ene", 2: "feb", 3: "mar", 4: "abr", 5: "may", 6: "jun",
    7: "jul", 8: "ago", 9: "sep", 10: "oct", 11: "nov", 12: "dic",
}

CLARO = dict(texto="#212F3D", fecha="#5D6D7E", linea="#D5DBDB", neutro="#8A8F98")
OSCURO = dict(texto="#EAECEE", fecha="#AAB7B8", linea="#515A5A", neutro="#8A8F98")

#cuaidado con mover esta plantilla, sobre escribe el style que trae stremlit para tener un linea visible

PLANTILLA = """
<style>
.tl {{ position: relative; margin: 8px 0 8px 10px; padding-left: 26px; }}
.tl::before {{
    content: "";
    position: absolute;
    left: 8px; top: 8px; bottom: 8px;
    width: 2px;
    background: {linea};
}}
.tl-item {{ position: relative; padding: 0 0 20px 20px; }}
.tl-item:last-child {{ padding-bottom: 2px; }}
.tl-dot {{
    position: absolute;
    left: 3px; top: 3px;
    width: 12px; height: 12px;
    border-radius: 50%;
    background: {neutro};
}}
.tl-item.programa .tl-dot {{ background: #2E86AB; }}
.tl-item.alerta .tl-dot {{ background: #C0392B; }}
.tl-item.oferta .tl-dot {{ background: #2A9D45; }}
.tl-fecha {{
    font-size: 0.78rem;
    font-weight: 700;
    color: {fecha};
    text-transform: uppercase;
    letter-spacing: 0.05em;
}}
.tl-evento {{ font-size: 0.95rem; color: {texto}; margin-top: 2px; line-height: 1.4; }}
.tl-item.alerta .tl-evento {{ font-weight: 600; }}
</style>
"""


def formatear_fecha(fecha):
    partes = fecha.split("-")
    mes = MESES[int(partes[1])]
    if len(partes) == 3:
        return f"{partes[2]} {mes} {partes[0]}"
    return f"{mes} {partes[0]}"


def construir_html(datos):
    colores = OSCURO if st.context.theme.type == "dark" else CLARO
    bloques = []
    for evento in datos["bienestar"]["linea_tiempo"]:
        tipo = evento.get("tipo", "neutro")
        bloques.append(
            f'  <div class="tl-item {tipo}">\n'
            f'    <span class="tl-dot"></span>\n'
            f'    <div class="tl-fecha">{formatear_fecha(evento["fecha"])}</div>\n'
            f'    <div class="tl-evento">{evento["evento"]}</div>\n'
            f'  </div>'
        )
    return PLANTILLA.format(**colores) + '<div class="tl">\n' + "\n".join(bloques) + "\n</div>"


def render(datos):
    st.markdown("### Lo que ha pasado, en orden")
    st.markdown(
        "Los hitos del programa y de Gran Bosques, del más antiguo al más reciente. "
        "El punto rojo marca lo que pesa más en la decisión.",
    )
    st.markdown(construir_html(datos), unsafe_allow_html=True)
    st.caption("Fuente: DOF, Presidencia de la República, Ayuntamiento de Tizimín, SDS y medios locales.")
