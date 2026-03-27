import asyncio
from pathlib import Path
from app.file_handler import AsyncFileProcessor

BASE_DIR = Path(__file__).resolve().parent.parent # points to project root


#------------------------------------------#
# Directory Watcher Class                  #
#------------------------------------------# 

class DirectoryWatcher:
    """
    Watches a specified directory for new JSON files 
    and processes them concurrently without blocking (asynchronous).
    """

    def __init__(self, inbox: str = BASE_DIR / "inbox", poll_interval: int = 1):
        self.inbox_path = Path(inbox).resolve()
        self.poll_interval = poll_interval
        self._seen_files = set()
        self.processor = AsyncFileProcessor()
        print(f"[Watcher] Inbox absolute path: {self.inbox_path}")
    
    async def watch_directory(self):
        """Continuously watch the directory for new JSON files."""
        while True:
            await self._scan()
            await asyncio.sleep(self.poll_interval)  # Wait before checking again
        
    async def _scan(self):
        """Scan directory and trigger processing for new files."""
        try:
            files = list(self.inbox_path.glob("*.json"))
            print(f"[Watcher] Found {len(files)} files")
            for file in files:
                full_path = str(file.resolve())

                # Skip already processed files
                if full_path in self._seen_files:
                    continue
                
                print(f"[Watcher] Processing: {file.name}")
                
                # Run processing in separate thread (non-blocking)
                asyncio.create_task(self.processor.process_file(full_path))
                
                self._seen_files.add(full_path)

                

        except Exception as e:
            print(f"Error watching directory: {e}")
