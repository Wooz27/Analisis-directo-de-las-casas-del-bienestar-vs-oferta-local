import sys
import time
import pymupdf
from rapidocr_onnxruntime import RapidOCR

pdf_path = r"C:\Users\Reyna\Desktop\vps ec2\gran-bosques-vs-bienestar\_trabajo\anexo_roo2026.pdf"
out_path = r"C:\Users\Reyna\Desktop\vps ec2\gran-bosques-vs-bienestar\_trabajo\roo_anexo_ocr.txt"

start_page = int(sys.argv[1]) if len(sys.argv) > 1 else 1
end_page = int(sys.argv[2]) if len(sys.argv) > 2 else None

ocr = RapidOCR()
doc = pymupdf.open(pdf_path)
total = len(doc)
if end_page is None:
    end_page = total

t0 = time.time()
results = []
for i in range(start_page - 1, min(end_page, total)):
    page = doc[i]
    pix = page.get_pixmap(dpi=150)
    img = pix.tobytes("png")
    result, _ = ocr(img)
    text = "\n".join([line[1] for line in result] if result else [""])
    results.append(f"\n===PAGE {i+1}===\n{text}")
    if (i + 1) % 10 == 0 or i + 1 == min(end_page, total):
        elapsed = time.time() - t0
        print(f"Page {i+1}/{total} done, {elapsed:.1f}s elapsed", flush=True)

with open(out_path, "a", encoding="utf-8") as f:
    f.write("\n".join(results))
    f.write("\n")
print("DONE", flush=True)
