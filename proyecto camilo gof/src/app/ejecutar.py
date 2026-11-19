# Abre StudyLink. En VS Code: abre este archivo y dale al boton de "play" (Run Python File).
import sys
from pathlib import Path

# para que Python encuentre el paquete "app" (funciona si este archivo
# esta en la raiz del proyecto o dentro de src/app)
carpeta = Path(__file__).resolve().parent
if carpeta.name == "app":
    carpeta = carpeta.parent
else:
    carpeta = carpeta / "src"
sys.path.insert(0, str(carpeta))

from app.main import main

main()
