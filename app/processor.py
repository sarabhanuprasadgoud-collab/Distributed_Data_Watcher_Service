import statistics
from typing import List
from app.model import SensorData

#------------------------------------------#
# Compute Statistics Function              #
#------------------------------------------# 
 
def compute_statistics(sensor_data_list: List[SensorData], window_size: int = 3) -> dict:
    """
    Computes average, moving average and outlier count from sensor values.
    Outliers are values beyond 2 standard deviations from mean.
    """
    if not sensor_data_list:
        return {"error": "No sensor data provided."}

    values = [data.value for data in sensor_data_list]

    # Mean (average)
    mean = statistics.mean(values)

    # Standard deviation (handle small dataset safely)
    std_dev = statistics.stdev(values) if len(values) > 1 else 0.0

    # Outliers detection
    outliers = [
        v for v in values 
        if abs(v - mean) > 2 * std_dev
    ]

    # Moving average
    moving_avg = []
    for i in range(len(values)):
        window = values[max(0, i - window_size + 1): i + 1]
        moving_avg.append(statistics.mean(window))

    return {
        "average": mean,
        "moving_average": moving_avg,
        "outliers_count": len(outliers)
    }