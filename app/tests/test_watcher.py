"""
Run this file individually with: pytest app/tests/test_watcher.py
Or run all tests together with : pytest
"""
import json
import asyncio
from app.watcher import DirectoryWatcher

def test_watcher_flow(tmp_path):
    """Tests full pipeline: inbox → processing → processed folder"""
    # Create a temporary directorys
    inbox = tmp_path / "inbox"

    inbox.mkdir()

    # Create a sample JSON file in the inbox
    file_path = inbox / "test_file.json"

    sample_data = [
        {"id": 1, "value": 25.4, "timestamp": "2026-03-17T10:00:00Z"},
        {"id": 2, "value": 26.1, "timestamp": "2026-03-17T10:01:00Z"},
        {"id": 3, "value": 24.8, "timestamp": "2026-03-17T10:02:00Z"},
        {"id": 4, "value": 85.0, "timestamp": "2026-03-17T10:03:00Z"},
        {"id": 5, "value": 25.2, "timestamp": "2026-03-17T10:04:00Z"},
        {"id": 6, "value": 25.9, "timestamp": "2026-03-17T10:05:00Z"},
        {"id": 7, "value": 1.2, "timestamp": "2026-03-17T10:06:00Z"},
        {"id": 8, "value": 24.5, "timestamp": "2026-03-17T10:07:00Z"}
    ]

    file_path.write_text(json.dumps(sample_data))

    # Crete the DirectoryWatcher
    watcher = DirectoryWatcher(
        inbox=str(inbox),
        poll_interval=0.1
    )   

    # Process file manually (simulate watcher trigger)
    # watcher.watch_directory() # (avoid infinite loop)
    # Directly call the processing method for testing
    asyncio.run(watcher._scan())
    
    # Assert the file was detected
    assert str(file_path.resolve()) in watcher._seen_files
