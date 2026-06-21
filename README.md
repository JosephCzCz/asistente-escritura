# Asistente de Escritura Automática

Aplicación integral para sugerir, corregir y generar texto utilizando modelos de lenguaje.

## Configuración del Backend
1. Navega al directorio `backend`.
2. Instala las dependencias: `pip install -r requirements.txt`
3. Crea un archivo `.env` y añade tu clave de API: `OPENAI_API_KEY=tu_clave_aqui`
4. Ejecuta el servidor de desarrollo: `uvicorn main:app --reload`

Inicia el servidor de desarrollo local con Uvicorn:

uvicorn main:app --reload

http://127.0.0.1:8000/docs