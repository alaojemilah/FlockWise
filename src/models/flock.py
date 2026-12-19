"""Flock data model and CRUD operations."""

import sqlite3
from typing import List, Optional
from datetime import datetime
from src.database.connection import get_db_connection


class Flock:
    def __init__(self, id: int = None, farm_id: int = None, name: str = None, breed: str = None,
                 production_type: str = None, initial_population: int = None, 
                 placement_date: str = None, status: str = 'planned', 
                 created_at: str = None, updated_at: str = None):
        self.id = id
        self.farm_id = farm_id
        self.name = name
        self.breed = breed
        self.production_type = production_type
        self.initial_population = initial_population
        self.placement_date = placement_date
        self.status = status
        self.created_at = created_at
        self.updated_at = updated_at

    @staticmethod
    def create(farm_id: int, name: str, production_type: str, initial_population: int, 
               placement_date: str, breed: str = None, status: str = None) -> 'Flock':
        """Create a new flock."""
        # If status is not provided, determine based on placement date
        if status is None:
            placement_datetime = datetime.strptime(placement_date, '%Y-%m-%d')
            today = datetime.now()
            status = 'planned' if placement_datetime.date() > today.date() else 'planned'
            
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO flocks (farm_id, name, breed, production_type, initial_population, 
                                  placement_date, status) 
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (farm_id, name, breed, production_type, initial_population, placement_date, status)
        )
        flock_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return Flock.get_by_id(flock_id)

    @staticmethod
    def get_all() -> List['Flock']:
        """Get all flocks."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM flocks ORDER BY farm_id, name")
        rows = cursor.fetchall()
        conn.close()
        
        flocks = []
        for row in rows:
            flock = Flock(
                id=row['id'],
                farm_id=row['farm_id'],
                name=row['name'],
                breed=row['breed'],
                production_type=row['production_type'],
                initial_population=row['initial_population'],
                placement_date=row['placement_date'],
                status=row['status'],
                created_at=row['created_at'],
                updated_at=row['updated_at']
            )
            flocks.append(flock)
            
        return flocks

    @staticmethod
    def get_by_id(flock_id: int) -> Optional['Flock']:
        """Get a flock by ID."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM flocks WHERE id = ?", (flock_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return Flock(
                id=row['id'],
                farm_id=row['farm_id'],
                name=row['name'],
                breed=row['breed'],
                production_type=row['production_type'],
                initial_population=row['initial_population'],
                placement_date=row['placement_date'],
                status=row['status'],
                created_at=row['created_at'],
                updated_at=row['updated_at']
            )
        return None

    @staticmethod
    def get_by_farm_id(farm_id: int) -> List['Flock']:
        """Get all flocks for a specific farm."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM flocks WHERE farm_id = ? ORDER BY name", (farm_id,))
        rows = cursor.fetchall()
        conn.close()
        
        flocks = []
        for row in rows:
            flock = Flock(
                id=row['id'],
                farm_id=row['farm_id'],
                name=row['name'],
                breed=row['breed'],
                production_type=row['production_type'],
                initial_population=row['initial_population'],
                placement_date=row['placement_date'],
                status=row['status'],
                created_at=row['created_at'],
                updated_at=row['updated_at']
            )
            flocks.append(flock)
            
        return flocks

    def update(self, **kwargs) -> bool:
        """Update flock information."""
        # Update attributes if provided
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
                
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            """UPDATE flocks SET farm_id = ?, name = ?, breed = ?, production_type = ?, 
                                 initial_population = ?, placement_date = ?, status = ? 
               WHERE id = ?""",
            (self.farm_id, self.name, self.breed, self.production_type, 
             self.initial_population, self.placement_date, self.status, self.id)
        )
        conn.commit()
        conn.close()
        
        return cursor.rowcount > 0

    def delete(self) -> bool:
        """Delete a flock."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM flocks WHERE id = ?", (self.id,))
        conn.commit()
        conn.close()
        
        return cursor.rowcount > 0

    def change_status(self, new_status: str) -> bool:
        """Change the status of the flock."""
        if new_status in ['planned', 'active', 'closed', 'sold']:
            return self.update(status=new_status)
        return False