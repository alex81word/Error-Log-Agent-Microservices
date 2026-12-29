import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from models.input_models import LogInput
from models.output_models import StructuredLog
from prompts.extraction_prompt import log_prompt

load_dotenv()

def create_structured_llm():
    if not os.getenv('OPENAI_API_KEY'):
        raise RuntimeError('Falta configurar OPENAI_API_KEY')
    llm = ChatOpenAI(
        model=os.getenv('OPENAI_MODEL', 'gpt-4.1-mini'),
        temperature=0,
        timeout=30,
        max_retries=2,
    )
    return llm.with_structured_output(StructuredLog)

def analyze_log(request: LogInput) -> StructuredLog:
    structured_llm = create_structured_llm()
    messages = log_prompt.format_messages(
        log_text=request.log_text,
        source_system=request.source_system or 'unknown',
        environment=request.environment,
        correlation_id=request.correlation_id or 'not provided',
    )
    result = structured_llm.invoke(messages)
    if not isinstance(result, StructuredLog):
        raise ValueError('El modelo no devolvió un StructuredLog válido')
    return result
