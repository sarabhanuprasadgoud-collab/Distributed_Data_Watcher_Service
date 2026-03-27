import asyncio
import json
import shutil
import os
from pathlib import Path
from app.model import SensorData
from app.model import ProcessedResult 
from app.processor import compute_statistics
from app.db import SQLiteDB
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent # points to project root
INBOX = BASE_DIR / "inbox"
PROCESSED = BASE_DIR / "processed"
ERROR = BASE_DIR / "error"

#------------------------------------------#
# AsyncFileProcessor class                 #
#------------------------------------------# 

class AsyncFileProcessor:
    """
    Handles file ingestion, validation, processing, persistence,
    and file lifecycle management.
    Methods are designed to be asynchronous to allow concurrent processing
    of multiple files without blocking the main event loop.
    """
    def __init__(self, inbox: str = INBOX, processed: str = PROCESSED, error: str = ERROR):
        self.inbox = str(inbox)
        self.processed = str(processed)
        self.error = str(error)
        self.db = SQLiteDB()  # Initialize database handler

        # Ensure directories exist
        os.makedirs(self.processed, exist_ok=True)
        os.makedirs(self.error, exist_ok=True)

    async def process_file(self, file_path: str) -> dict:
        """Process a single JSON file."""
        file_name = os.path.basename(file_path)

        try:
            # Read JSON file
            raw_data = await asyncio.to_thread(self._read_json, file_path)

            # Validate each record using Pydantic (simple approach)
            data = await asyncio.to_thread(self._validate, raw_data)

            # Compute statistics and identify outliers
            stats = await asyncio.to_thread(compute_statistics, data)

            # Create a ProcessedResult object
            result = ProcessedResult(
                filename=file_name,
                average_value=stats["average"],
                outlier_count=stats["outliers_count"],
                processed_at=datetime.now(timezone.utc).isoformat()
            )

            # Insert into database
            await asyncio.to_thread(self.db.insert_result,result)

            # Move file to processed directory
            await asyncio.to_thread(
                 shutil.move, 
                 file_path, 
                 os.path.join(self.processed, file_name)
            )
            
        except Exception as e:
            print(f"Error processing {file_name}: {e}")

            # Move file to error directory
            await asyncio.to_thread(
                 shutil.move, 
                 file_path, 
                 os.path.join(self.error, file_name)
            ) 

    # ------------------------
    # Internal sync helpers  
    # ------------------------

    def _read_json(self, filepath: str):
        with open(filepath, "r") as f:
            return json.load(f)

    def _validate(self, raw_data):
        return [SensorData(**item) for item in raw_data]