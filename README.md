# SkyLogix — Weather Data Pipeline

A Python ETL pipeline that fetches live weather data from the OpenWeatherMap API, stores raw + normalized data in MongoDB, and writes cleaned records into PostgreSQL.

This project was built by setting up a full end-to-end data engineering workflow: environment setup in WSL, API integration, NoSQL staging in MongoDB, and structured relational storage in PostgreSQL, all orchestrated using Python.

---

## Pipeline Overview

1. **Environment Setup**
   - Created project folder and initialized Git repository
   - Cloned repository into VS Code
   - Initially attempted setup in Git Bash, but switched to WSL (Ubuntu) due to `venv` and dependency issues
   - Created and activated Python virtual environment inside project root

2. **API Setup**
   - Created OpenWeatherMap account
   - Generated API key
   - Stored API key securely in `.env` file

3. **Database Setup**
   - Installed and configured MongoDB
   - Created database and collection for raw weather data
   - Installed PostgreSQL and created database using pgAdmin4
   - Prepared relational schema for structured weather observations

4. **ETL Pipeline Flow**
   - **Fetch** — `src/weather_client.py` calls the OpenWeatherMap API for each city
   - **Normalize** — `src/normalize.py` converts raw API response into a consistent schema
   - **Store (MongoDB)** — `src/ingest_weather.py` upserts normalized documents, deduplicated by `city + country_code + observed_at`
   - **Load (PostgreSQL)** — `src/ingest_pg.py` reads from MongoDB, flattens documents, and inserts into PostgreSQL while avoiding duplicates

---

## PostgreSQL Schema

Table: `weather_observations`

| Column         | Type      | Description |
|---------------|----------|-------------|
| city          | TEXT     | City name |
| country       | TEXT     | Country code (e.g. US, GB) |
| longitude     | FLOAT    | Geographic longitude |
| latitude      | FLOAT    | Geographic latitude |
| temperature   | FLOAT    | Temperature (Kelvin by default) |
| humidity      | FLOAT    | Relative humidity (%) |
| pressure      | FLOAT    | Atmospheric pressure (hPa) |
| wind_speed    | FLOAT    | Wind speed (m/s) |
| wind_direction| FLOAT    | Wind direction (degrees) |
| observed_at   | TIMESTAMP| Observation timestamp (UTC) |
| provider      | TEXT     | Data source (e.g. openweathermap) |

**Unique constraint:**

(city, country, observed_at)


---

## Setup

1. ### Clone repository and enter project folder:
```git clone https://github.com/SamDewriter/weather_skylogix.git```
```cd weather_skylogix```
### Create environment variables:
```cp .env.example .env```
### Create and activate virtual environment:
```python3 -m venv env```
```source env/bin/activate```
### Install dependencies:
```pip install -r requirements.txt```
### Run pipeline:
```python main.py ```
### Project Structure
weather_skylogix/
├── main.py
├── requirements.txt
├── .env.example
└── src/
    ├── weather_client.py
    ├── normalize.py
    ├── mongo_client.py
    ├── ingest_weather.py
    ├── ingest_pg.py
    └── ingest.py
## Final Execution Flow
- API key loaded from .env
- Weather data fetched from OpenWeatherMap API
- Raw + normalized data stored in MongoDB
- Data transformed and loaded into PostgreSQL
- Deduplication enforced via (city, country, observed_at) constraint
- Full pipeline executed via:
```python main.py```

After successful end-to-end execution, changes were committed:

```git add .```
```git commit -m "Complete ETL pipeline: API → MongoDB → PostgreSQL"```

## Outcome

This project demonstrates a full data engineering workflow including:

- Environment setup using WSL2
- Python virtual environments
- REST API integration
- MongoDB NoSQL ingestion layer
- PostgreSQL relational data modeling
- ETL pipeline orchestration in Python