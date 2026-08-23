import altair as alt
import pandas as pd

from calculos.simulador import tabla_subsidios
from util import COLOR_BIENESTAR, COLOR_GRANBOSQUES, COLOR_NEUTRO


def grafica_tabulador(datos):
    df = tabla_subsidios(datos)
    return (
        alt.Chart(df)
        .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
        .encode(
            x=alt.X("Ingreso:N", sort=list(df["Ingreso"]),
                    axis=alt.Axis(title="Ingreso mensual familiar", labelAngle=-45)),
            y=alt.Y("Subsidio:Q", scale=alt.Scale(domain=[0, 100]),
                    axis=alt.Axis(title="% de subsidio")),
            color=alt.value(COLOR_BIENESTAR),
            tooltip=[
                alt.Tooltip("Ingreso:N", title="Ingreso mensual"),
                alt.Tooltip("Subsidio:Q", title="Subsidio (%)", format=".1f"),
            ],
        )
        .properties(height=320)
    )


def grafica_avance(datos):
    df = pd.DataFrame({
        "Ámbito": ["Nacional (jun-2026)", "Yucatán (meta estatal)"],
        "Avance": [
            datos["bienestar"]["nacional"]["avance_porcentaje_jun2026"],
            datos["bienestar"]["yucatan"]["avance_meta_porcentaje"],
        ],
    })
    return (
        alt.Chart(df)
        .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
        .encode(
            x=alt.X("Ámbito:N", axis=alt.Axis(title=None, labelAngle=0, labelLimit=220)),
            y=alt.Y("Avance:Q", scale=alt.Scale(domain=[0, 100]),
                    axis=alt.Axis(title="% de avance")),
            color=alt.value(COLOR_BIENESTAR),
            tooltip=[
                alt.Tooltip("Ámbito:N", title="Ámbito"),
                alt.Tooltip("Avance:Q", title="Avance (%)", format=".1f"),
            ],
        )
        .properties(height=300)
    )


def grafica_municipios(datos):
    casas = datos["bienestar"]["yucatan"]["distribucion_construccion"]
    df = pd.DataFrame([
        {"Municipio": municipio, "Casas": cantidad}
        for municipio, cantidad in casas.items()
    ])
    df["color"] = [COLOR_BIENESTAR if m == "Tizimín" else COLOR_NEUTRO for m in df["Municipio"]]
    return (
        alt.Chart(df)
        .mark_bar(cornerRadiusEnd=4)
        .encode(
            y=alt.Y("Municipio:N", sort=alt.SortField(field="Casas", order="ascending"),
                    axis=alt.Axis(title=None)),
            x=alt.X("Casas:Q", axis=alt.Axis(title="Casas en construcción")),
            color=alt.Color("color:N", scale=None, legend=None),
            tooltip=[
                alt.Tooltip("Municipio:N", title="Municipio"),
                alt.Tooltip("Casas:Q", title="Casas", format=","),
            ],
        )
        .properties(height=300)
    )


def grafica_restricciones(datos):
    df = pd.DataFrame(datos["bienestar"]["duracion_reglas"])
    return (
        alt.Chart(df)
        .mark_bar(cornerRadiusEnd=4)
        .encode(
            x=alt.X("anos:Q", scale=alt.Scale(domain=[0, 30]),
                    axis=alt.Axis(title="Duración en años")),
            y=alt.Y("nombre:N", sort=alt.SortField(field="anos", order="descending"),
                    axis=alt.Axis(title=None, labelLimit=300)),
            color=alt.value(COLOR_BIENESTAR),
            tooltip=[
                alt.Tooltip("nombre:N", title="Regla"),
                alt.Tooltip("anos:Q", title="Años", format=".0f"),
                alt.Tooltip("detalle:N", title="Detalle"),
            ],
        )
        .properties(height=280)
    )


def grafica_pago_acumulado(df_curva):
    return (
        alt.Chart(df_curva)
        .mark_line(strokeWidth=3)
        .encode(
            x=alt.X("anio:Q", scale=alt.Scale(domain=[0, 30]),
                    axis=alt.Axis(title="Años desde hoy")),
            y=alt.Y("monto:Q", axis=alt.Axis(title="Pagado acumulado (MXN)", format="$,.0f")),
            color=alt.Color(
                "opcion:N",
                scale=alt.Scale(
                    domain=["Casa del Bienestar", "Gran Bosques (lote + construcción)"],
                    range=[COLOR_BIENESTAR, COLOR_GRANBOSQUES],
                ),
                legend=alt.Legend(title=None, orient="bottom"),
            ),
            tooltip=[
                alt.Tooltip("anio:Q", title="Año"),
                alt.Tooltip("opcion:N", title="Opción"),
                alt.Tooltip("monto:Q", title="Pagado", format="$,.0f"),
            ],
        )
        .properties(height=420)
    )
