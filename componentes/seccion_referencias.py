import pandas as pd
import streamlit as st


def render(datos):
    st.markdown("## 6. Conclusiones y referencias")

    st.markdown("""
    En resumen, no es "casa gratis contra lote caro". Es elegir entre un programa
    federal que entrega una casa con reglas estrictas y, en Tizimín, sin fecha
    cierta de entrega, y un lote que es tuyo desde la firma, con cuota fija, 4 años
    para liquidarlo y libertad para construir.

    ¿Cuál conviene? Depende de tu bolsillo, de tu paciencia y de si quieres
    construir a tu medida. Los números están arriba y las fuentes al final.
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
