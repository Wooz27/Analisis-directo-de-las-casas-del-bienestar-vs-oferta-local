import re

path = r"C:\Users\Reyna\Desktop\vps ec2\gran-bosques-vs-bienestar\_trabajo\roo_anexo_tess.txt"
text = open(path, encoding="utf-8").read()
lines = text.split("\n")
print("Total lines:", len(lines))

keywords = {
    "modificar": r"modific",
    "enajenar": r"enajen",
    "rentar": r"rent|arrend",
    "traspasar": r"traspas",
    "10 años": r"diez a[ñn]os|10 a[ñn]os",
    "años genérico": r"\b\d{1,2}\s*a[ñn]os|diez a[ñn]os",
    "impago": r"impago|incumpl",
    "rescindir": r"rescind",
    "recuperar": r"recuperaci[oó]n de la vivienda|recuperar la vivienda",
    "mensualidad": r"mensualidad",
    "tasa": r"tasa (cero|0|inter[eé]s|de inter[eé]s)",
    "600/630 mil": r"600\s*,?\s*000|630\s*,?\s*000|seiscientos",
    "30% ingreso": r"30\s*%|treinta por ciento|un tercio",
    "habitada": r"habitat|habitad|residencia|permanente",
    "ampliación": r"ampliaci[oó]n",
    "condominio": r"condominio|copropiedad",
    "herencia": r"hered|sucesi[oó]n",
    "venta": r"venta|comercializ",
    "uso exclusivo": r"uso exclusiv|uso personal",
    "plazo": r"plazo de \d|\d+ (a[ñn]os|meses) (de )?(pago|amortizaci[oó]n|cr[eé]dito)",
}

for name, pat in keywords.items():
    hits = [(i, l.strip()) for i, l in enumerate(lines) if re.search(pat, l, re.IGNORECASE)]
    print(f"\n===== {name}: {len(hits)} hits =====")
    for i, l in hits[:12]:
        print(f"L{i}: {l[:220]}")
