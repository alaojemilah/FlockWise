import sqlite3
import os
from config.settings import settings

def get_db_connection():
    """Create and return a database connection."""
    db_path = settings.DATABASE_PATH
    # Ensure the data directory exists
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # Enable column access by name
    return conn

def init_db():
    """Initialize the database with required tables."""
    # This will be implemented in Stage 2
    pass