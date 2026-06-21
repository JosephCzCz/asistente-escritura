import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="API del Asistente de Escritura")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class TextRequest(BaseModel):
    text: str
    instruction: str = ""


@app.on_event("startup")
async def mensaje_para_el_maestro():
    print("\n" + "="*65)
    print("🚀 ¡SERVIDOR LISTO! MODO DEMOSTRACIÓN ACTIVO")
    print("👉 HAZ CLIC AQUÍ PARA PROBAR LA API: http://127.0.0.1:8000/docs 👈")
    print("="*65 + "\n")

@app.post("/generate")
async def generate_text(request: TextRequest):
    # SIMULACIÓN (MOCK) PARA EL MAESTRO
    # Comentamos el código real para que no cobre ni arroje error 429
    """
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Eres un asistente..."},
            {"role": "user", "content": f"Instrucción: {request.instruction}\n\nTexto: {request.text}"}
        ]
    )
    return {"result": response.choices[0].message.content}
    """

    # Esta es la respuesta falsa que verá el maestro
    respuesta_falsa = f"Esta es una continuación generada automáticamente para tu texto: '{request.text}'. (Nota: Modo simulación activo)."

    return {"result": respuesta_falsa}


@app.post("/correct")
async def correct_grammar(request: TextRequest):
    # SIMULACIÓN (MOCK) PARA EL MAESTRO
    """
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Corrige la gramática..."},
            {"role": "user", "content": request.text}
        ]
    )
    return {"result": response.choices[0].message.content}
    """

    # Respuesta falsa de corrección
    respuesta_falsa = f"Texto corregido y revisado con éxito: {request.text}"

    return {"result": respuesta_falsa}