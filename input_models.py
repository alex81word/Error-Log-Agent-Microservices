from typing import Literal
from pydantic import BaseModel, Field, field_validator

Environment = Literal['production', 'staging', 'development']

class LogInput(BaseModel):
    log_text: str = Field(min_length=10, max_length=10000)
    source_system: str | None = None
    environment: Environment = 'production'
    processing_timestamp: str | None = None
    correlation_id: str | None = None

    @field_validator('log_text')
    @classmethod
    def validate_log_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError('log_text no puede estar vacío')
        return value
