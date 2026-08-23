import json
from pathlib import Path

CARPETA_PROYECTO = Path(__file__).parent

COLOR_BIENESTAR = "#2E86AB"
COLOR_GRANBOSQUES = "#2A9D45"
COLOR_NEUTRO = "#9AA3AF"


def cargar_datos() -> dict:
    return json.loads((CARPETA_PROYECTO / "data.json").read_text(encoding="utf-8"))


def cargar_articulo() -> str:
    return (CARPETA_PROYECTO / "articulo.md").read_text(encoding="utf-8")


def fmt_moneda(valor) -> str:
    return f"${valor:,.0f}"
