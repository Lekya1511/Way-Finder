# Wayfinder – AI Travel Recommendation System

Wayfinder is a Flask + React application for destination recommendations, budget estimation, weather, itinerary generation, route optimization, and saved trips. **MySQL 8.0+ is the default production database.** SQLite remains available only as a lightweight option for automated tests.

## Project structure

- `backend/app.py` – Flask API, authentication, database access, and initialization.
- `backend/engine.py` – recommendation, budget, itinerary, and route algorithms.
- `backend/schema.sql` – MySQL schema.
- `backend/schema_sqlite.sql` – SQLite schema for tests.
- `backend/seed_data.py` – sample destinations and attractions.
- `backend/tests/` – automated backend tests.
- `frontend/` – React + Vite user interface.

## Requirements

- Python 3.10+
- Node.js 18+
- MySQL Server 8.0+

## Windows PowerShell setup

### 1. Create the MySQL database

Start MySQL Server, then open MySQL Workbench or a terminal and execute:

```sql
CREATE DATABASE wayfinder_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
```

The application creates its tables and inserts the sample destination/attraction data automatically when it starts for the first time.

### 2. Configure the backend

```powershell
cd travel-ai\backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `backend\.env` and set your own MySQL credentials:

```env
DB_ENGINE=mysql
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=YOUR_MYSQL_PASSWORD
DB_NAME=wayfinder_db
SECRET_KEY=replace-with-a-long-random-secret
FLASK_DEBUG=false
PORT=5000
```

Do not commit `.env` or share your database password.

### 3. Start the Flask API

From the `backend` directory, with the virtual environment activated:

```powershell
python app.py
```

The API runs at `http://localhost:5000`. Verify it by opening `http://localhost:5000/api/health`; a successful response reports `status: ok` and `database: mysql`.

### 4. Start the React frontend

Open a second PowerShell terminal:

```powershell
cd travel-ai\frontend
npm install
npm run dev
```

Open the Vite URL printed in the terminal (normally `http://localhost:5173`). The Vite development server proxies `/api` requests to Flask at port 5000.

## Run automated tests

The existing tests use an isolated temporary SQLite database so they do not require a running MySQL server:

```powershell
cd travel-ai\backend
.\.venv\Scripts\Activate.ps1
$env:DB_ENGINE = "sqlite"
$env:DATABASE = "$env:TEMP\wayfinder-tests.db"
pytest -q
Remove-Item Env:DB_ENGINE
Remove-Item Env:DATABASE
```

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | API and database health check |
| POST | `/api/register` | Create an account |
| POST | `/api/login` | Log in and receive a bearer token |
| GET | `/api/destinations?q=` | List/search destinations |
| POST | `/api/recommend` | Rank destinations for preferences and budget |
| GET | `/api/weather?lat=&lon=` | Seven-day Open-Meteo forecast |
| POST | `/api/itinerary` | Build a day-wise itinerary and budget |
| POST | `/api/route` | Optimize the order of selected places |
| GET/POST | `/api/trips` | List or save authenticated trips |
| DELETE | `/api/trips/<id>` | Delete an authenticated user's trip |

## Database notes

- MySQL connections are configured through environment variables; credentials are not hardcoded.
- SQL statements use parameterized values.
- InnoDB foreign keys enforce relationships between users, trips, destinations, and attractions.
- Deleting a user cascades to their saved trips; deleting a destination cascades to its attractions.
- Passwords are stored as Werkzeug password hashes, never as plaintext.
- The weather endpoint depends on the external Open-Meteo service and returns a clear error if it is unavailable.

## Troubleshooting

- **Access denied:** verify `DB_USER` and `DB_PASSWORD` in `.env`.
- **Unknown database:** create `wayfinder_db` using the SQL in Step 1.
- **Can't connect to MySQL:** make sure the MySQL service is running and `DB_HOST`/`DB_PORT` are correct.
- **Missing PyMySQL:** activate the virtual environment and run `pip install -r requirements.txt`.
- **Frontend cannot reach API:** keep Flask running on port 5000 and Vite on port 5173.
