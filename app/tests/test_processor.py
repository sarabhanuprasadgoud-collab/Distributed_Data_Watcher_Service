"""
Run this file individually with: pytest app/tests/test_processor.py
Or run all tests together with : pytest
"""
from app.processor import compute_statistics

def test_compute_statistics_normal_case():
    """
    Tests type safety and presence of:
    - average
    - moving_average
    - outliers
    """
    data = [
        type("SensorData", (), {"value": 10})(),
        type("SensorData", (), {"value": 12})(),
        type("SensorData", (), {"value": 14})(),
        type("SensorData", (), {"value": 200})(),  # Outlier
    ]

    result = compute_statistics(data)

    # Type safety checks
    assert isinstance(result["average"], (int, float))
    assert isinstance(result["moving_average"], list)
    assert isinstance(result["outliers_count"], int)


def test_compute_statistics_no_outliers():
    data = [
        type("SensorData", (), {"value": 10})(),
        type("SensorData", (), {"value": 12})(),
        type("SensorData", (), {"value": 14})(),
        type("SensorData", (), {"value": 200})(),
    ]
    result = compute_statistics(data)
    assert result["average"] == 59.0
    assert result["outliers_count"] == 0


def test_compute_statistics_moving_average():
    """
    Validates moving average calculation with window size=3.
    """
    data = [
        type("SensorData", (), {"value": 10})(),
        type("SensorData", (), {"value": 20})(),
        type("SensorData", (), {"value": 30})(),
        type("SensorData", (), {"value": 40})(),
    ]
    result = compute_statistics(data, window_size=3)

    # Expected moving average: [10, 15, 20, 30]
    assert result["moving_average"] == [10.0, 15.0, 20.0, 30.0]

    
