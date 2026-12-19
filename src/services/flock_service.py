
"""Flock service layer for business logic and validation."""

from typing import List, Optional
from datetime import date, datetime

from src.models.flock import Flock
from src.models.farm import Farm


def normalize_date(value):
    """Convert date or datetime values to YYYY-MM-DD strings."""
    if isinstance(value, datetime):
        return value.date().isoformat()

    if isinstance(value, date):
        return value.isoformat()

    try:
        return datetime.strptime(str(value), '%Y-%m-%d').date().isoformat()
    except (ValueError, TypeError):
        raise ValueError("Invalid date format. Use YYYY-MM-DD")


def create_flock(farm_id: int, name: str, production_type: str,
                 initial_population: int, placement_date, breed: str = None) -> Flock:
    """Create a new flock with validation."""

    if not name or not name.strip():
        raise ValueError("Flock name is required")

    if len(name.strip()) > 100:
        raise ValueError("Flock name must be 100 characters or less")

    if production_type not in ['layers', 'broilers', 'breeders']:
        raise ValueError("Invalid production type")

    if initial_population <= 0:
        raise ValueError("Initial population must be greater than 0")

    farm = Farm.get_by_id(farm_id)

    if not farm:
        raise ValueError("Farm not found")

    if not farm.can_accept_new_flocks():
        raise ValueError("Cannot create flock for inactive farm")

    existing_flocks = Flock.get_by_farm_id(farm_id)

    for flock in existing_flocks:
        if flock.name.lower() == name.lower().strip():
            raise ValueError("A flock with this name already exists in this farm")

    placement_date = normalize_date(placement_date)

    placement_datetime = datetime.strptime(placement_date, '%Y-%m-%d')
    today = datetime.now()
    status = 'planned' if placement_datetime.date() >= today.date() else 'planned'

    return Flock.create(
        farm_id,
        name.strip(),
        production_type,
        initial_population,
        placement_date,
        breed,
        status
    )


def get_all_flocks() -> List[Flock]:
    """Get all flocks."""
    return Flock.get_all()


def get_flock_by_id(flock_id: int) -> Optional[Flock]:
    """Get a flock by ID."""
    return Flock.get_by_id(flock_id)


def get_flocks_by_farm_id(farm_id: int) -> List[Flock]:
    """Get all flocks for a specific farm."""
    return Flock.get_by_farm_id(farm_id)


def update_flock(flock_id: int, **kwargs) -> bool:
    """Update flock information with validation."""

    flock = Flock.get_by_id(flock_id)

    if not flock:
        raise ValueError("Flock not found")

    if 'status' in kwargs and kwargs['status'] not in [
        'planned', 'active', 'closed', 'sold'
    ]:
        raise ValueError("Invalid status")

    if 'production_type' in kwargs and kwargs['production_type'] not in [
        'layers', 'broilers', 'breeders'
    ]:
        raise ValueError("Invalid production type")

    if 'initial_population' in kwargs and kwargs['initial_population'] <= 0:
        raise ValueError("Initial population must be greater than 0")

    if 'placement_date' in kwargs:
        kwargs['placement_date'] = normalize_date(kwargs['placement_date'])

    return flock.update(**kwargs)


def change_flock_status(flock_id: int, new_status: str) -> bool:
    """Change the status of a flock."""

    if new_status not in ['planned', 'active', 'closed', 'sold']:
        raise ValueError("Invalid status")

    flock = Flock.get_by_id(flock_id)

    if not flock:
        raise ValueError("Flock not found")

    return flock.change_status(new_status)


def validate_flock_name(farm_id: int, name: str,
                        exclude_flock_id: int = None) -> bool:
    """Check whether a flock name is valid and unique within a farm."""

    if not name or not name.strip():
        return False

    if len(name.strip()) > 100:
        return False

    existing_flocks = Flock.get_by_farm_id(farm_id)

    for flock in existing_flocks:
        if exclude_flock_id and flock.id == exclude_flock_id:
            continue

        if flock.name.lower() == name.lower().strip():
            return False

    return True
