from pydantic import BaseModel, StrictInt, StrictStr, StrictFloat, GetCoreSchemaHandler
from datetime import datetime, timezone
from pydantic_core import core_schema

# The expected format Example is: "2026-03-17T10:00:00Z"
DATETIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
EXPECTED_FORMAT = "Please provide a string in the format: YYYY-MM-DDTHH:MM:SSZ"


class StrictTimeStamp(str):
    @classmethod
    def __get_pydantic_core_schema__(cls, source, handler: GetCoreSchemaHandler):
        return core_schema.no_info_after_validator_function(
            cls.validate,
            core_schema.str_schema()
        )
    
    @classmethod
    def validate(cls, value):
        if isinstance(value, datetime):
            raise TypeError("datetime objects are not allowed. {EXPECTED_FORMAT} .")
        
        if isinstance(value, str):
            try:
                dt = datetime.fromisoformat(value.replace("Z", "+00:00"))   # Parse ISO string to UTC datetime
                if dt.tzinfo is None:                                       # Ensure timezone-aware
                    raise ValueError("Invalid timestamp, timezone must be included.")
                dt = dt.astimezone(timezone.utc)                            # Normalize to UTC (no data loss)
                return dt.isoformat()                                       # ISO format string for SQLite storage
            
            except ValueError:
                raise ValueError(f"Invalid timestamp format: {value}. {EXPECTED_FORMAT} .")
            
        raise ValueError(f"Invalid type for timestamp: {type(value)}. {EXPECTED_FORMAT} .")


#------------------------------------------#
# Input data model with strict validation  #
#------------------------------------------#  
    
class SensorData(BaseModel):
    """
    Represents a single sensor data record from input JSON 
    Enforces strict typing with strict type validation.
    """
    id: StrictInt
    value: StrictFloat
    timestamp: StrictTimeStamp
    model_config = {
        "extra": "forbid", # Reject unexpected fields
    }


#------------------------------------------#
# Output data model with strict validation #
#------------------------------------------#

class ProcessedResult(BaseModel):
    """
    Represents the processed result of sensor data.
    Enforces strict typing for data integrity and provides a structure
    optimized for seamless interaction with SQLite storage.
    """
    filename: StrictStr
    average_value: StrictFloat
    outlier_count: StrictInt
    processed_at: StrictStr # already ISO formatted string for DB storage

    model_config = {
        "extra" : "forbid"
    }

    def to_db_tuple(self) -> tuple:
        """
        Convert model to tuple suitable for SQLite insertion.
        """
        return (
            self.filename,
            float(self.average_value),
            int(self.outlier_count),
            self.processed_at  # already string for DB
        )