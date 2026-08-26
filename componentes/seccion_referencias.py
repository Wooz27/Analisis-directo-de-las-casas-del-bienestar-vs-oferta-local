import pandas as pd
import streamlit as st


def render(datos):
    st.markdown("## 6. Conclusiones y referencias")

    st.markdown("""
    No es "casa gratis contra lote caro". Es elegir entre dos formas distintas de
    tener un patrimonio, cada una con sus ventajas:

    **Ventajas de la Casa del Bienestar**
    - Cuesta mucho menos al principio: en Tizimín el costo referencial es de
      $500,000 y se paga con el 30% de tu ingreso, sin interés.
    - Si tu ingreso es bajo, el subsidio federal cubre una buena parte del precio.
    - Es una vivienda terminada: no tienes que construir ni tramitar permisos.

    **Ventajas de la oferta local (Gran Bosques)**
    - El lote es tuyo desde que firmas: escrituración inmediata, sin esperar a que
      el gobierno construya ni ganar un sorteo.
    - Puedes disponer de él a tu gusto: venderlo, rentarlo, usarlo para negocio o
      hipotecarlo en caso de un apuro.
    - Construyes lo que quieras, cuando quieras, sin prototipo fijo.
    - Cuota fija de $5,250 durante 48 meses: sabes cuánto pagarás siempre.

    **Lo que la Casa del Bienestar no te deja hacer**
    - No la puedes vender ni rentar mientras dure el convenio.
    - Si ocurre un accidente, no la puedes hipotecar: el terreno no es tuyo, es
      del régimen de condominio.
    - En Tizimín son departamentos de tres plantas: compartes el terreno con
      otros beneficiarios y dependes del condominio.

    En resumen: la Casa del Bienestar es más barata a cambio de ceder el control
    de la propiedad; el lote local cuesta más pero te deja disponer libremente de
    lo que es tuyo. Depende de tu bolsillo, tu paciencia y lo que valores: precio
    bajo o libertad de decisión.
    """)

    st.info(
        "**Sobre el autor.** Este análisis fue hecho por Reynaldo Manzanilla, estudiante "
        "de Data Science en IEU Puebla. Las cifras provienen de fuentes públicas (DOF, "
        "Gobierno de Yucatán y medios locales) y de cálculos propios; todos los datos "
        "editables viven en el archivo data.json."
    )

    df_fuentes = pd.DataFrame(datos["fuentes"]).rename(columns={
        "id": "Nº",
        "medio": "Fuente",
        "titulo": "Documento",
        "url": "Enlace",
        "url_anexo": "Anexo (PDF)",
    })[["Nº", "Fuente", "Documento", "Enlace", "Anexo (PDF)"]]

    with st.expander("Ver referencias y fuentes de datos"):
        st.dataframe(
            df_fuentes,
            hide_index=True,
            width="stretch",
            column_config={
                "Enlace": st.column_config.LinkColumn("Ver fuente"),
                "Anexo (PDF)": st.column_config.LinkColumn("Ver anexo"),
            },
        )