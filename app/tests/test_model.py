"""
Run this file individually with: pytest app/tests/test_model.py
Or run all tests together with : pytest
"""
import pytest
from pydantic import ValidationError
from app.model import SensorData

def test_valid_sensor_data():
    """Validates correct parsing of sensor data"""

    obj = SensorData(
        id=1, 
        value=25.4, 
        timestamp="2026-03-17T10:00:00+00:00"
    )

    assert obj.id == 1
    assert obj.value == 25.4


def test_invalid_id_type():
    """Ensures strict typing: id must be int"""
    with pytest.raises(ValidationError):
        SensorData(
            id="1",                                 # wrong type
            value=25.4,
            timestamp="2026-03-17T10:00:00+00:00"
        )
    

def test_invalid_value_type():
    """Ensures strict typing: value must be float"""
    with pytest.raises(ValidationError):
        SensorData(
            id=1,
            value="25.4",                           # wrong type
            timestamp="2026-03-17T10:00:00+00:00"
        )   


def test_invalid_timestamp_format():
    """Ensures timestamp must be in ISO format"""
    with pytest.raises(ValidationError):
        SensorData(
            id=1,
            value=25.4,
            timestamp="March 17, 2026 10:00:00"     # wrong format
        )
