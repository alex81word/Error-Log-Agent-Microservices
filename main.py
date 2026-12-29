from fastapi import FastAPI, HTTPException
from models.input_models import LogInput
from models.output_models import StructuredLog
from services.log_analyzer import analyze_log

app = FastAPI(title='LLM Log Analyzer API', version='1.0.0', description='Extracción estructurada de logs mediante LangChain y OpenAI')

@app.get('/health')
def health_check():
    return {'status': 'healthy', 'service': 'LLM Log Analyzer'}

@app.post('/analyze', response_model=StructuredLog)
def analyze_endpoint(request: LogInput):
    try:
        return analyze_log(request)
    except Exception as exc:
        raise HTTPException(status_code=502, detail='No se pudo procesar el log. Revisa la configuración y los registros del servidor.') from exc
