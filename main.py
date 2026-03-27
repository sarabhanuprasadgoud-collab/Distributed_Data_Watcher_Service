"""
SRS Consulting Inc. - FastAPI Application 
Distributed Data Watcher Service
Author: Sara Bhanu Prasad Goud
"""
import asyncio
from pathlib import Path
from app.watcher import DirectoryWatcher

BASE_DIR = Path(__file__).resolve().parent  # points to project root

async def main(inbox: str = BASE_DIR / "inbox", poll_interval: float = 1.0) -> None:
    """
    Entry point for Distributed Data Watcher Service.
    - Starts directory monitoring
    - Processes incoming JSON files asynchronously
    """
    watcher = DirectoryWatcher(inbox, poll_interval)  # Poll every 1 second
    print("Starting Distributed Data Watcher Service...")

    # Keep watching the inbox folder forever until interrupted
    await watcher.watch_directory()  




if __name__ == "__main__":
    try:
        asyncio.run(main("./inbox"))
    except KeyboardInterrupt:
        print("Distributed Data Watcher Service stopped manually.")
    except Exception as e:
        print(f"Unexpected error occurred: {e}")