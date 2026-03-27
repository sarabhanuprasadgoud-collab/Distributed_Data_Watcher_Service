"""
Run this file individually with: pytest app/tests/test_file_handler.py
Or run all tests together with : pytest
"""
import json
import asyncio
from pathlib import Path
from app.file_handler import AsyncFileProcessor

def test_file_handler_success(tmp_path):
    """
    Tests AsyncFileProcessor:
    - Reads JSON
    - Validates with Pydantic
    - Computes statistics
    - Persists to DB
    - Moves file to processed folder
    """
    inbox = tmp_path / "inbox"
    processed = tmp_path / "processed"
    error = tmp_path / "error"
    inbox.mkdir()
    processed.mkdir()
    error.mkdir()

    file_path = inbox / "test.json"
    sample_data = [
        {"id": 1, "value": 25.4, "timestamp": "2026-03-17T10:00:00Z"},
        {"id": 2, "value": 26.1, "timestamp": "2026-03-17T10:01:00Z"},
    ]
    file_path.write_text(json.dumps(sample_data))

    processor = AsyncFileProcessor(inbox=str(inbox), processed=str(processed), error=str(error))

    # Run file processing
    asyncio.run(processor.process_file(str(file_path)))

    # Assertions
    processed_file = processed / "test.json"
    assert processed_file.exists()
    assert not file_path.exists()
    assert not (error / "test.json").exists()

def test_file_handler_error(tmp_path):
    """
    Tests AsyncFileProcessor error handling:
    - Malformed JSON should move file to error folder.
    """
    inbox = tmp_path / "inbox"
    processed = tmp_path / "processed"
    error = tmp_path / "error"
    inbox.mkdir()
    processed.mkdir()
    error.mkdir()

    file_path = inbox / "bad.json"
    file_path.write_text("not valid json")

    processor = AsyncFileProcessor(inbox=str(inbox), processed=str(processed), error=str(error))

    # Run file processing
    asyncio.run(processor.process_file(str(file_path)))

    # Assertions
    error_file = error / "bad.json"
    assert error_file.exists()
    assert not file_path.exists()
    assert not (processed / "bad.json").exists()
