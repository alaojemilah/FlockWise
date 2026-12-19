"""Data validation functions."""

def validate_farm_name(name: str) -> bool:
    """Validate farm name."""
    if not name or not name.strip():
        return False
    return len(name.strip()) <= 100


def validate_flock_name(name: str) -> bool:
    """Validate flock name."""
    if not name or not name.strip():
        return False
    return len(name.strip()) <= 100


def validate_production_type(production_type: str) -> bool:
    """Validate production type."""
    return production_type in ['layers', 'broilers', 'breeders']


def validate_initial_population(population: int) -> bool:
    """Validate initial population."""
    return isinstance(population, int) and population > 0


def validate_date_format(date_str: str) -> bool:
    """Validate date format (YYYY-MM-DD)."""
    if not date_str or not isinstance(date_str, str):
        return False
    
    try:
        from datetime import datetime
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def validate_status(status: str) -> bool:
    """Validate flock status."""
    return status in ['planned', 'active', 'closed', 'sold']


def validate_location(location: str) -> bool:
    """Validate location."""
    return location is None or len(location) <= 200