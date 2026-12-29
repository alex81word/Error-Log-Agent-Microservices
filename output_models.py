from typing import Literal
from pydantic import BaseModel, Field

ErrorType = Literal['timeout', 'authentication', 'validation', 'network', 'database', 'dependency_failure', 'configuration', 'unknown']
Severity = Literal['critical', 'warning', 'info']

class RelatedError(BaseModel):
    error_type: ErrorType
    severity: Severity
    affected_component: str
    error_message: str

class StructuredLog(BaseModel):
    error_type: ErrorType
    severity: Severity
    affected_component: str
    suggested_action: str
    error_message: str
    timestamp: str | None = None
    confidence_score: float = Field(ge=0.0, le=1.0)
    related_errors: list[RelatedError] = Field(default_factory=list)
