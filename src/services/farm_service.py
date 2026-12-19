"""Farm service layer for business logic and validation."""

from typing import List, Optional
from src.models.farm import Farm
from src.models.flock import Flock


def create_farm(name: str, location: str = None) -> Farm:
    """Create a new farm with validation."""
    # Validate farm name
    if not name or not name.strip():
        raise ValueError("Farm name is required")
    
    if len(name.strip()) > 100:
        raise ValueError("Farm name must be 100 characters or less")
    
    if location and len(location) > 200:
        raise ValueError("Location must be 200 characters or less")
    
    return Farm.create(name.strip(), location)


def get_all_farms() -> List[Farm]:
    """Get all farms."""
    return Farm.get_all()


def get_farm_by_id(farm_id: int) -> Optional[Farm]:
    """Get a farm by ID."""
    return Farm.get_by_id(farm_id)


def get_active_farms() -> List[Farm]:
    """Get all active farms."""
    return Farm.get_active_farms()


def update_farm(farm_id: int, name: str = None, location: str = None, 
                is_active: bool = None) -> bool:
    """Update farm information with validation."""
    farm = Farm.get_by_id(farm_id)
    if not farm:
        raise ValueError("Farm not found")
    
    # Validate inputs
    if name is not None:
        if not name.strip():
            raise ValueError("Farm name cannot be empty")
        if len(name.strip()) > 100:
            raise ValueError("Farm name must be 100 characters or less")
        name = name.strip()
    
    if location is not None and len(location) > 200:
        raise ValueError("Location must be 200 characters or less")
    
    return farm.update(name, location, is_active)


def deactivate_farm(farm_id: int) -> bool:
    """Deactivate a farm."""
    return update_farm(farm_id, is_active=False)


def reactivate_farm(farm_id: int) -> bool:
    """Reactivate a farm."""
    return update_farm(farm_id, is_active=True)


def can_farm_accept_new_flocks(farm_id: int) -> bool:
    """Check if a farm can accept new flocks."""
    farm = Farm.get_by_id(farm_id)
    return farm.can_accept_new_flocks() if farm else False