import streamlit as st

from graficas.chart import grafica_restricciones


def render(datos):
    st.markdown("## 3. Las letras chiquitas: lo que firmas")

    st.markdown("""
    Estas son las reglas que aplican a la casa, todas tomadas de las Reglas de
    Operación 2026 y del Manual de Operaciones. Se leen solas, así que aquí van
    directas:
    """)

    for numero, regla in enumerate(datos["bienestar"]["restricciones"], start=1):
        fuente = f" *(Fuente {regla['fuente']})*" if regla.get("fuente") else ""
        st.markdown(f"**{numero}.** {regla['titulo']}. {regla['detalle']}{fuente}")

    st.markdown("### Ambiente compartido")
    st.markdown("""
    La vivienda del programa se entrega en régimen de condominio: es un espacio 
    compartido con otros compradores, similar a un departamento en edificio. 
    El terreno no te pertenece de forma individual, incluso después de 10 años. 
    La propiedad es en copropiedad con los demás beneficiarios del fraccionamiento.
    """)

    st.markdown("### ¿Cuántos años dura cada regla?")
    st.altair_chart(grafica_restricciones(datos), width="stretch")
    st.caption("Fuente: Reglas de Operación 2026 (DOF), apartados H e I y Anexo 11.")
