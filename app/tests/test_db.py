"""
Run this file individually with: pytest app/tests/test_db.py
Or run all tests together with : pytest
"""
import os
from app.db import SQLiteDB
from app.model import SensorData, ProcessedResult

def test_sqlite_db(tmp_path):
    """Tests SQLite DB insert and retrieval"""

    # Setup
    db_path = tmp_path / "test_db.sqlite"
    db = SQLiteDB(str(db_path))

    # Ensure table is created explicitly
    db.create_table()  

    # prepare a sample processed result
    processed_result = ProcessedResult(
        filename="sample.json", 
        average_value=25.4, 
        outlier_count=0, 
        processed_at="2026-03-17T10:00:00+00:00"
    )
    
    # Insert into DB
    db.insert_result(processed_result)
    
    # Fetch from DB afetr inserting
    results = db.fetch_results() 

    # Assertions
    assert isinstance(results, list)
    assert len(results) == 1

    row = results[0]
    assert row[0] == "sample.json"
    assert row[1] == 25.4
    assert row[2] == 0
    assert row[3] == "2026-03-17T10:00:00+00:00"

def test_db_cleanup():
    """Ensures test DB is removed after test run"""
    if os.path.exists("test_db.sqlite"):
        os.remove("test_db.sqlite")

    assert not os.path.exists("test_db.sqlite")
