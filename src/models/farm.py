"""Farm data model and CRUD operations."""

import sqlite3
from typing import List, Optional
from src.database.connection import get_db_connection


class Farm:
    def __init__(self, id: int = None, name: str = None, location: str = None, 
                 is_active: bool = True, created_at: str = None, updated_at: str = None):
        self.id = id
        self.name = name
        self.location = location
        self.is_active = is_active
        self.created_at = created_at
        self.updated_at = updated_at

    @staticmethod
    def create(name: str, location: str = None) -> 'Farm':
        """Create a new farm."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO farms (name, location) VALUES (?, ?)",
            (name, location)
        )
        farm_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return Farm.get_by_id(farm_id)

    @staticmethod
    def get_all() -> List['Farm']:
        """Get all farms."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM farms ORDER BY name")
        rows = cursor.fetchall()
        conn.close()
        
        farms = []
        for row in rows:
            farm = Farm(
                id=row['id'],
                name=row['name'],
                location=row['location'],
                is_active=bool(row['is_active']),
                created_at=row['created_at'],
                updated_at=row['updated_at']
            )
            farms.append(farm)
            
        return farms

    @staticmethod
    def get_by_id(farm_id: int) -> Optional['Farm']:
        """Get a farm by ID."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM farms WHERE id = ?", (farm_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return Farm(
                id=row['id'],
                name=row['name'],
                location=row['location'],
                is_active=bool(row['is_active']),
                created_at=row['created_at'],
                updated_at=row['updated_at']
            )
        return None

    @staticmethod
    def get_active_farms() -> List['Farm']:
        """Get all active farms."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM farms WHERE is_active = 1 ORDER BY name")
        rows = cursor.fetchall()
        conn.close()
        
        farms = []
        for row in rows:
            farm = Farm(
                id=row['id'],
                name=row['name'],
                location=row['location'],
                is_active=bool(row['is_active']),
                created_at=row['created_at'],
                updated_at=row['updated_at']
            )
            farms.append(farm)
            
        return farms

    def update(self, name: str = None, location: str = None, is_active: bool = None) -> bool:
        """Update farm information."""
        if name is not None:
            self.name = name
        if location is not None:
            self.location = location
        if is_active is not None:
            self.is_active = is_active
            
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE farms SET name = ?, location = ?, is_active = ? WHERE id = ?",
            (self.name, self.location, self.is_active, self.id)
        )
        conn.commit()
        conn.close()
        
        return cursor.rowcount > 0

    def delete(self) -> bool:
        """Delete a farm (soft delete by setting is_active to False)."""
        return self.update(is_active=False)

    def get_flocks(self) -> List['Flock']:
        """Get all flocks associated with this farm."""
        from src.models.flock import Flock
        return Flock.get_by_farm_id(self.id)

    def can_accept_new_flocks(self) -> bool:
        """Check if this farm can accept new flocks."""
        return self.is_active