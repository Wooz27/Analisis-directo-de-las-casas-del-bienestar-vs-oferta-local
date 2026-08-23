import pandas as pd


def calcular_bienestar(ingreso_mensual, costo_vivienda, datos):
    costos = datos["bienestar"]["costos"]
    mensualidad = ingreso_mensual * costos["porcentaje_ingreso_mensualidad"]
    plazo_max = costos["plazo_maximo_meses"]

    if mensualidad <= 0:
        return {"mensualidad": 0, "monto_recuperable": 0, "subsidio": costo_vivienda,
                "plazo_meses": 0, "subsidio_pct": 100.0}

    monto_recuperable = min(costo_vivienda, mensualidad * plazo_max)
    subsidio = costo_vivienda - monto_recuperable
    return {
        "mensualidad": mensualidad,
        "monto_recuperable": monto_recuperable,
        "subsidio": subsidio,
        "plazo_meses": round(monto_recuperable / mensualidad),
        "subsidio_pct": subsidio / costo_vivienda * 100,
    }


def calcular_granbosques(metros_construccion, costo_m2, datos):
    gb = datos["granbosques"]
    costo_construccion = metros_construccion * costo_m2
    return {
        "total_lote": gb["total_financiado"],
        "costo_construccion": costo_construccion,
        "total_general": gb["total_financiado"] + costo_construccion,
    }


def tabla_subsidios(datos):
    costos = datos["bienestar"]["costos"]
    costo_ref = costos["costo_referencia_dof"]
    factor = costos["porcentaje_ingreso_mensualidad"] * costos["plazo_maximo_meses"]
    ingresos = datos["bienestar"]["tabulador_oficial_dof"]["ingresos_mensuales"]

    filas = []
    for ingreso in ingresos:
        subsidio_pct = max(0.0, (1 - ingreso * factor / costo_ref) * 100)
        filas.append({"Ingreso": f"${ingreso:,}", "Subsidio": round(subsidio_pct, 1)})
    return pd.DataFrame(filas)


def curvas_pago_30_anios(resultado_bienestar, resultado_granbosques, datos):
    gb = datos["granbosques"]
    filas = []
    for anio in range(31):
        meses = anio * 12
        pagado_bienestar = min(resultado_bienestar["mensualidad"] * meses,
                            resultado_bienestar["monto_recuperable"])
        pagado_granbosques = (resultado_granbosques["costo_construccion"]
                            + gb["enganche"]
                              + gb["mensualidad"] * min(meses, gb["meses"]))
        filas.append({"anio": anio, "opcion": "Casa del Bienestar",
                    "monto": round(pagado_bienestar)})
        filas.append({"anio": anio, "opcion": "Gran Bosques (lote + construcción)",
                    "monto": round(pagado_granbosques)})
    return pd.DataFrame(filas)
