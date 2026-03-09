from fastapi import FastAPI, UploadFile, File
from PIL import Image
import io
from pix2tex.cli import LatexOCR
from latex2sympy2 import latex2sympy
import sympy

app = FastAPI()
model = LatexOCR()

@app.get("/")
def home():
    return {"mensaje": "La API de Matemáticas está funcionando correctamente."}

@app.post("/escanear")
async def escanear_problema(file: UploadFile = File(...)):
    try:
        image_data = await file.read()
        img = Image.open(io.BytesIO(image_data))
        
        # 1. Leer imagen
        formula_latex = model(img)
        
        # 2. Convertir a matemáticas y resolver
        expresion = latex2sympy(formula_latex)
        resultado = sympy.simplify(expresion)
        resultado_latex = sympy.latex(resultado)

        return {
            "success": True, 
            "formula_detectada": formula_latex,
            "resultado": resultado_latex
        }
    except Exception as e:
        return {"success": False, "error": str(e)}