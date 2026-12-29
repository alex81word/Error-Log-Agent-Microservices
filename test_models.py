import pytest
from pydantic import ValidationError
from models.input_models import LogInput
from models.output_models import StructuredLog

def test_valid_log_input():
    request = LogInput(log_text='Request timeout calling payment-api')
    assert request.environment == 'production'

def test_blank_log_is_rejected():
    with pytest.raises(ValidationError):
        LogInput(log_text='          ')

def test_confidence_must_be_between_zero_and_one():
    with pytest.raises(ValidationError):
        StructuredLog(error_type='timeout', severity='warning', affected_component='payment-api', suggested_action='Retry', error_message='Timeout', confidence_score=1.5)
