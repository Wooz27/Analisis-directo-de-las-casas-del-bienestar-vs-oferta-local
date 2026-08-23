from streamlit.testing.v1 import AppTest

at = AppTest.from_file(r"C:\Users\Reyna\Desktop\vps ec2\gran-bosques-vs-bienestar\app.py", default_timeout=60)
at.run()

if at.exception:
    for e in at.exception:
        print("EXCEPCION:", e.value)
        print(e.stack_trace)
    raise SystemExit(1)

print("APP_OK: sin excepciones")
import sys
sys.stdout.reconfigure(encoding="utf-8")
print("Titulos:", [t.value for t in at.title])
