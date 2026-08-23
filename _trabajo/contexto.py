import re

path = r"C:\Users\Reyna\Desktop\vps ec2\gran-bosques-vs-bienestar\_trabajo\roo_anexo_tess.txt"
lines = open(path, encoding="utf-8").read().split("\n")

def window(center, before, after, label):
    print(f"\n{'='*20} {label} (line {center}) {'='*20}")
    for i in range(max(0, center - before), min(len(lines), center + after)):
        print(f"L{i}: {lines[i].strip()}")

window(1582, 25, 25, "VIVIENDA ADECUADA / CONDOMINIO (def)")
window(2152, 20, 60, "REGLA DECIMA CAUSAS INCUMPLIMIENTO")
window(2232, 15, 15, "5 ANOS SUBSIDIO")
window(2566, 40, 60, "ESQUEMA COFINANCIAMIENTO 30%")
window(3162, 25, 40, "CONDOMINIO 25 UMA")
window(4124, 10, 25, "CONVENIO ADQUISICION")
window(4719, 15, 45, "INCUMPLIMIENTO OBLIGACIONES")
window(7421, 30, 30, "MONTO RECUPERABLE 30% INGRESO")
window(945, 8, 15, "DEFINICIONES CONVENIO/ENAJENA")

pats = {
    "plazo": r"plazo",
    "amortizacion": r"amortiz",
    "credito": r"cr[eé]dito",
    "financiamiento": r"financiamiento",
    "30 años": r"30 a[ñn]os|treinta a[ñn]os",
    "días": r"\d+\s*d[ií]as",
    "interés": r"inter[eé]s",
    "subsidio": r"subsidio",
    "ahorro previo": r"ahorro previo",
    "enganche": r"enganche|aportaci[oó]n inicial",
    "sistema de pensiones": r"sistema de pensiones|financiera",
}
print("\n\n################ PATTERNS ################")
for name, pat in pats.items():
    hits = [(i, l.strip()) for i, l in enumerate(lines) if re.search(pat, l, re.IGNORECASE)]
    print(f"\n----- {name}: {len(hits)} -----")
    for i, l in hits[:15]:
        print(f"L{i}: {l[:200]}")
