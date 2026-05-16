import os

from dotenv import load_dotenv
from pymongo import MongoClient

from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    String,
    Float,
    DateTime,
    UniqueConstraint
)

from sqlalchemy.dialects.postgresql import insert


load_dotenv()

# PostgreSQL environment variables
PG_HOST = os.getenv("PG_HOST")
PG_PORT = os.getenv("PG_PORT")
PG_DATABASE = os.getenv("PG_DATABASE")
PG_USER = os.getenv("PG_USER")
PG_PASSWORD = os.getenv("PG_PASSWORD")

# MongoDB environment variables
MONGO_URI = os.getenv("MONGO_URI")
MONGODB_NAME = os.getenv("MONGODB_NAME")
MONGODB_COLLECTION_NAME = os.getenv("MONGODB_COLLECTION_NAME")


DATABASE_URL = (
    f"postgresql://{PG_USER}:{PG_PASSWORD}"
    f"@{PG_HOST}:{PG_PORT}/{PG_DATABASE}"
)

engine = create_engine(DATABASE_URL)

metadata = MetaData()


# Create a table in PostgreSQL

# Columns: city, country, longitude, latitude, temperature, humidity, pressure, wind_speed, wind_direction, observed_at, provider.

# Write the clean data to PostgreSQL, ensuring no duplicates based on city, country, and observed_at timestamp.

weather_table = Table(
    "weather_observations",
    metadata,

    Column("city", String),
    Column("country", String),

    Column("longitude", Float),
    Column("latitude", Float),

    Column("temperature", Float),
    Column("humidity", Float),
    Column("pressure", Float),

    Column("wind_speed", Float),
    Column("wind_direction", Float),

    Column("observed_at", DateTime),

    Column("provider", String),

    UniqueConstraint(
        "city",
        "country",
        "observed_at",
        name="uq_weather_obs"
    )
)


def create_table():
    metadata.create_all(engine)


# Get data from MongoDB

def fetch_mongo_docs():

    client = MongoClient(MONGO_URI)

    collection = client[MONGODB_NAME][MONGODB_COLLECTION_NAME]

    return list(collection.find())


# Transform MongoDB documents into PostgreSQL rows

def transform_document(doc):

    return {

        "city": doc.get("city"),

        "country": doc.get("country_code"),

        "longitude": doc.get("coordinates", {}).get("lon"),

        "latitude": doc.get("coordinates", {}).get("lat"),

        "temperature": doc.get("metrics", {}).get("temperature"),

        "humidity": doc.get("metrics", {}).get("humidity"),

        "pressure": doc.get("metrics", {}).get("pressure"),

        "wind_speed": doc.get("metrics", {}).get("wind_speed"),

        "wind_direction": doc.get("metrics", {}).get("wind_direction"),

        "observed_at": doc.get("observed_at"),

        "provider": doc.get("provider")
    }


# Get data from MongoDB, transform it, and write to PostgreSQL

def ingest_to_postgres():

    create_table()

    docs = fetch_mongo_docs()

    if not docs:
        print("No MongoDB documents found.")
        return

    with engine.begin() as conn:

        for doc in docs:

            row = transform_document(doc)

            stmt = insert(weather_table).values(**row)

            stmt = stmt.on_conflict_do_nothing(
                constraint="uq_weather_obs"
            )

            conn.execute(stmt)

    print("PostgreSQL ingestion complete.")