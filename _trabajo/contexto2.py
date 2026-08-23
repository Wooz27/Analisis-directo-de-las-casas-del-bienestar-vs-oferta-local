path = r"C:\Users\Reyna\Desktop\vps ec2\gran-bosques-vs-bienestar\_trabajo\roo_anexo_tess.txt"
lines = open(path, encoding="utf-8").read().split("\n")

def window(center, before, after, label):
    print(f"\n{'='*20} {label} (line {center}) {'='*20}")
    for i in range(max(0, center - before), min(len(lines), center + after)):
        print(f"L{i}: {lines[i].strip()}")

window(3872, 25, 20, "PLAZO PAGOS HASTA 30")
window(2340, 15, 25, "PLAZO ACORDADO PAGO")
window(2058, 20, 25, "TABLA AMORTIZACION ENTREGA VIVIENDA")

print("\n\n################ RESTO CONVOCATORIA PVB (L7450-7850) ################")
for i in range(7450, min(7850, len(lines))):
    print(f"L{i}: {lines[i].strip()}")
