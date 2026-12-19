
import sqlite3
import os
from config.settings import settings


def get_db_connection():
    """Create and return a database connection."""
    db_path = settings.DATABASE_PATH

    os.makedirs(os.path.dirname(db_path), exist_ok=True)

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def init_db():
    """Initialize database tables without deleting existing data."""
    conn = get_db_connection()
    cursor = conn.cursor()

    # Farms table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS farms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            location TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active BOOLEAN DEFAULT 1
        )
    """)

    # Flocks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS flocks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            farm_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            breed TEXT,
            production_type TEXT CHECK(
                production_type IN ('layers', 'broilers', 'breeders')
            ) NOT NULL,
            initial_population INTEGER NOT NULL CHECK(initial_population > 0),
            placement_date DATE NOT NULL,
            status TEXT DEFAULT 'planned' CHECK(
                status IN ('planned', 'active', 'closed', 'sold')
            ) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (farm_id) REFERENCES farms (id) ON DELETE RESTRICT,
            UNIQUE(farm_id, name)
        )
    """)

    # Daily flock records
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS daily_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            flock_id INTEGER NOT NULL,
            record_date DATE NOT NULL,
            mortality INTEGER NOT NULL DEFAULT 0 CHECK(mortality >= 0),
            culling INTEGER NOT NULL DEFAULT 0 CHECK(culling >= 0),
            feed_kg REAL NOT NULL DEFAULT 0 CHECK(feed_kg >= 0),
            water_liters REAL NOT NULL DEFAULT 0 CHECK(water_liters >= 0),
            eggs_collected INTEGER NOT NULL DEFAULT 0 CHECK(eggs_collected >= 0),
            cracked_eggs INTEGER NOT NULL DEFAULT 0 CHECK(cracked_eggs >= 0),
            health_observations TEXT,
            vaccination_medication TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (flock_id) REFERENCES flocks(id) ON DELETE RESTRICT,
            UNIQUE(flock_id, record_date)
        )
    """)

    # Indexes
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_flocks_farm_id
        ON flocks(farm_id)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_flocks_status
        ON flocks(status)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_records_flock_id
        ON daily_records(flock_id)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_records_date
        ON daily_records(record_date)
    """)

    # Existing update triggers
    cursor.execute("""
        CREATE TRIGGER IF NOT EXISTS update_farms_updated_at
        AFTER UPDATE ON farms
        BEGIN
            UPDATE farms
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = NEW.id;
        END
    """)

    cursor.execute("""
        CREATE TRIGGER IF NOT EXISTS update_flocks_updated_at
        AFTER UPDATE ON flocks
        BEGIN
            UPDATE flocks
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = NEW.id;
        END
    """)

    # Daily record update trigger
    cursor.execute("""
        CREATE TRIGGER IF NOT EXISTS update_daily_records_updated_at
        AFTER UPDATE ON daily_records
        BEGIN
            UPDATE daily_records
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = NEW.id;
        END
    """)

    conn.commit()
    conn.close()
