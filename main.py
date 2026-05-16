from src.ingest_weather import ingest_once, ensure_indexes
from src.ingest_pg import ingest_to_postgres

if __name__ == "__main__":
    ensure_indexes()
    ingest_once(None)
    # Write clean to pg
    ingest_to_postgres()