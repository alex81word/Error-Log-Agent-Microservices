import gradio as gr
from models.input_models import LogInput
from services.log_analyzer import analyze_log

def process_log(log_text, source_system, environment, correlation_id):
    try:
        request = LogInput(log_text=log_text, source_system=source_system or None, environment=environment, correlation_id=correlation_id or None)
        return analyze_log(request).model_dump()
    except Exception as exc:
        return {'error': str(exc)}

demo = gr.Interface(
    fn=process_log,
    inputs=[gr.Textbox(lines=12, label='Log de entrada'), gr.Textbox(label='Sistema origen', value='n8n'), gr.Dropdown(['production', 'staging', 'development'], value='production', label='Entorno'), gr.Textbox(label='Correlation ID')],
    outputs=gr.JSON(label='Resultado estructurado'),
    title='LLM Log Analyzer',
    description='Analiza logs y extrae errores, severidad y acciones sugeridas.'
)

if __name__ == '__main__':
    demo.launch()
