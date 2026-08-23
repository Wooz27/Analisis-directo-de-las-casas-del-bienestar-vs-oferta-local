import os
import subprocess
import time
import pymupdf

base = r"C:\Users\Reyna\Desktop\vps ec2\gran-bosques-vs-bienestar\_trabajo"
pdf_path = os.path.join(base, "anexo_roo2026.pdf")
out_path = os.path.join(base, "roo_anexo_tess.txt")
tess = r"C:\Program Files\tesseract-OCR\tesseract.exe"

doc = pymupdf.open(pdf_path)
total = len(doc)
t0 = time.time()
with open(out_path, "w", encoding="utf-8") as f:
    for i in range(total):
        page = doc[i]
        pix = page.get_pixmap(dpi=200)
        png = os.path.join(base, f"_page_{i+1:03d}.png")
        pix.save(png)
        env = dict(os.environ, TESSDATA_PREFIX=r"C:\Users\Reyna\Desktop\vps ec2\gran-bosques-vs-bienestar\_trabajo\tessdata")
        r = subprocess.run([tess, png, "stdout", "-l", "spa", "--psm", "4"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
        f.write(f"\n===PAGE {i+1}===\n{r.stdout}\n")
        os.remove(png)
        if (i + 1) % 10 == 0:
            print(f"Page {i+1}/{total}, {time.time()-t0:.0f}s", flush=True)
print("DONE", flush=True)
