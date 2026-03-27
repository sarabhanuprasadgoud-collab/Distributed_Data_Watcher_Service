import sqlite3
from typing import List, Tuple
from app.model import ProcessedResult

#------------------------------------------#
# SQLiteDB class                           #
#------------------------------------------# 
class SQLiteDB:
    """
    SQLite database handler for processed sensor results.
    Provides methods for table creation, insertion, and fetching.
    """
    def __init__(self, db_name: str = "results.db") -> None:
        self.db_name = db_name
        self.create_table()
    
    def create_table(self):
        """Create results table if it does not exist."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS results (
                    filename TEXT,
                    average_value REAL,
                    outlier_count INTEGER,
                    processed_at TEXT
                )
            ''')
            conn.commit()

    def insert_result(self, result: ProcessedResult):
        """Insert a processed result into the database."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                '''
                INSERT INTO results (filename, average_value, outlier_count, processed_at)
                VALUES (?, ?, ?, ?)
                ''', 
                result.to_db_tuple()
            )
            conn.commit()

    def fetch_results(self) -> List[Tuple]:
        """Fetch all records from the results table."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM results')
            return cursor.fetchall()
        
    def fetch_result_by_filename(self, filename: str) -> List[Tuple]:
        """Fetch records for a specific file."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM results WHERE filename = ?', (filename,))
            return cursor.fetchall()