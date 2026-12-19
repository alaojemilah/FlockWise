
from datetime import date
from src.database.connection import get_db_connection


def save_daily_record(
    flock_id,
    record_date,
    mortality=0,
    culling=0,
    feed_kg=0,
    water_liters=0,
    eggs_collected=0,
    cracked_eggs=0,
    health_observations="",
    vaccination_medication=""
):
    """Save a daily flock record or update that flock's record for the date."""

    numeric_values = {
        "Mortality": mortality,
        "Culling": culling,
        "Feed": feed_kg,
        "Water": water_liters,
        "Eggs collected": eggs_collected,
        "Cracked eggs": cracked_eggs
    }

    for label, value in numeric_values.items():
        if value is None or value < 0:
            raise ValueError(f"{label} cannot be negative.")

    if int(mortality) != mortality or int(culling) != culling:
        raise ValueError("Mortality and culling must be whole numbers.")

    if int(eggs_collected) != eggs_collected:
        raise ValueError("Eggs collected must be a whole number.")

    if int(cracked_eggs) != cracked_eggs:
        raise ValueError("Cracked eggs must be a whole number.")

    if cracked_eggs > eggs_collected:
        raise ValueError("Cracked eggs cannot exceed eggs collected.")

    if isinstance(record_date, date):
        record_date = record_date.isoformat()

    conn = get_db_connection()

    try:
        flock = conn.execute(
            "SELECT id FROM flocks WHERE id = ?",
            (flock_id,)
        ).fetchone()

        if not flock:
            raise ValueError("The selected flock does not exist.")

        existing = conn.execute(
            """
            SELECT id FROM daily_records
            WHERE flock_id = ? AND record_date = ?
            """,
            (flock_id, record_date)
        ).fetchone()

        values = (
            int(mortality),
            int(culling),
            float(feed_kg),
            float(water_liters),
            int(eggs_collected),
            int(cracked_eggs),
            health_observations,
            vaccination_medication
        )

        if existing:
            conn.execute(
                """
                UPDATE daily_records
                SET mortality = ?,
                    culling = ?,
                    feed_kg = ?,
                    water_liters = ?,
                    eggs_collected = ?,
                    cracked_eggs = ?,
                    health_observations = ?,
                    vaccination_medication = ?
                WHERE id = ?
                """,
                values + (existing["id"],)
            )
        else:
            conn.execute(
                """
                INSERT INTO daily_records (
                    flock_id,
                    record_date,
                    mortality,
                    culling,
                    feed_kg,
                    water_liters,
                    eggs_collected,
                    cracked_eggs,
                    health_observations,
                    vaccination_medication
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (flock_id, record_date) + values
            )

        conn.commit()

    finally:
        conn.close()


def get_records_by_flock_id(flock_id):
    """Retrieve daily records for one flock."""

    conn = get_db_connection()

    try:
        rows = conn.execute(
            """
            SELECT * FROM daily_records
            WHERE flock_id = ?
            ORDER BY record_date DESC
            """,
            (flock_id,)
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def get_all_records():
    """Retrieve all daily records with their farm and flock names."""

    conn = get_db_connection()

    try:
        rows = conn.execute(
            """
            SELECT
                dr.*,
                f.name AS flock_name,
                f.farm_id,
                fa.name AS farm_name,
                f.production_type,
                f.initial_population
            FROM daily_records dr
            JOIN flocks f ON dr.flock_id = f.id
            JOIN farms fa ON f.farm_id = fa.id
            ORDER BY dr.record_date DESC
            """
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def get_records_by_date_range(flock_id, start_date, end_date):
    """Retrieve records within a date range."""

    conn = get_db_connection()

    try:
        rows = conn.execute(
            """
            SELECT * FROM daily_records
            WHERE flock_id = ?
              AND record_date BETWEEN ? AND ?
            ORDER BY record_date ASC
            """,
            (flock_id, str(start_date), str(end_date))
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()
