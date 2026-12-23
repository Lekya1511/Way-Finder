
import json
import os
import secrets
import sqlite3
import urllib.request

from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlencode, urlparse, unquote
from decimal import Decimal
from functools import wraps

from flask import Flask, request, jsonify, g
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv

import engine
import seed_data


# =====================================================
# CONFIGURATION
# =====================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(BASE_DIR, ".env"))

# SQLite is the default database.
# Set DB_ENGINE=mysql in .env to use MySQL.

DB_ENGINE = (
    "mysql"
    if os.getenv("DATABASE_URL")
    else os.getenv("DB_ENGINE", "sqlite")
).lower()

SQLITE_PATH = os.getenv(
    "DATABASE",
    os.path.join(BASE_DIR, "travel.db")
)

app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv(
    "SECRET_KEY",
    "development-only-change-me"
)

CORS(
    app,
    resources={
        r"/api/*": {
            "origins": os.getenv(
                "FRONTEND_ORIGIN",
                "https://lekya1511.github.io"
            )
        }
    }
)


# =====================================================
# JSON HELPERS
# =====================================================

def parse_json(value, default=None):

    if value is None:
        return default

    if isinstance(value, (list, dict)):
        return value

    try:
        return json.loads(value)

    except (ValueError, TypeError):
        return default


def serialize_value(value):

    if isinstance(value, (list, dict)):
        return json.dumps(value)

    return value


# =====================================================
# DATABASE CONNECTION
# =====================================================

class DB:

    def __init__(self, connection, engine_name):
        self.connection = connection
        self.engine_name = engine_name

    def execute(self, query, params=()):

        if self.engine_name == "sqlite":
            return self.connection.execute(query, params)

        cursor = self.connection.cursor()
        cursor.execute(query.replace("?", "%s"), params)

        return cursor

    def commit(self):
        self.connection.commit()

    def rollback(self):
        self.connection.rollback()

    def close(self):
        self.connection.close()


def connect_db():

    if DB_ENGINE == "sqlite":

        directory = os.path.dirname(SQLITE_PATH)

        if directory:
            os.makedirs(directory, exist_ok=True)

        conn = sqlite3.connect(
            SQLITE_PATH,
            timeout=30
        )

        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")

        return DB(conn, "sqlite")

    if DB_ENGINE != "mysql":
        raise RuntimeError(
            "DB_ENGINE must be either sqlite or mysql."
        )

    try:
        import pymysql
        from pymysql.cursors import DictCursor

    except ImportError as exc:
        raise RuntimeError(
            "PyMySQL is missing. Run: pip install pymysql"
        ) from exc

    database_url = os.getenv("DATABASE_URL")

    if database_url:
        parsed = urlparse(database_url)

        if parsed.scheme not in ("mysql", "mysql+pymysql"):
            raise RuntimeError("Unsupported DATABASE_URL scheme.")

        conn = pymysql.connect(
            host=parsed.hostname,
            port=parsed.port or 3306,
            user=unquote(parsed.username or ""),
            password=unquote(parsed.password or ""),
            database=unquote(parsed.path.lstrip("/")),
            charset="utf8mb4",
            cursorclass=DictCursor,
            autocommit=False,
            connect_timeout=15
        )

    else:
        conn = pymysql.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "wayfinder_db"),
            charset="utf8mb4",
            cursorclass=DictCursor,
            autocommit=False,
            connect_timeout=15
        )

    return DB(conn, "mysql")



def db():

    if "db" not in g:
        g.db = connect_db()

    return g.db


@app.teardown_appcontext
def close_db(exception=None):

    connection = g.pop("db", None)

    if connection:

        if exception:
            connection.rollback()

        connection.close()


# =====================================================
# DESTINATION IMAGE SEARCH TERMS
# =====================================================

IMAGE_SEARCH_TERMS = {

    "Jaipur": "Jaipur Hawa Mahal Amber Fort Rajasthan India",

    "Kyoto": "Kyoto Kiyomizu dera temple Japan",

    "Lisbon": "Lisbon Portugal Belem Tower city",

    "Ubud Bali": "Ubud Bali rice terraces Indonesia",

    "Hyderabad": "Hyderabad Charminar India",

    "Goa": "Goa beaches India coastline",

    "Munnar": "Munnar tea plantations Kerala India",

    "Manali": "Manali Himalayan mountains Himachal Pradesh",

    "Leh Ladakh": "Leh Ladakh Pangong lake mountains India",

    "Varanasi": "Varanasi Ganges ghats India",

    "Agra": "Taj Mahal Agra India",

    "Rishikesh": "Rishikesh Lakshman Jhula Ganges India",

    "Hampi": "Hampi Virupaksha temple stone ruins India",

    "Ooty": "Ooty Nilgiri hills tea gardens India",

    "Tokyo": "Tokyo Japan skyline Mount Fuji",

    "Bangkok": "Bangkok Wat Arun Thailand",

    "Singapore": "Singapore Marina Bay Sands skyline",

    "Hanoi": "Hanoi Hoan Kiem Lake Vietnam",

    "Kathmandu": "Kathmandu Nepal Durbar Square",

    "Siem Reap": "Angkor Wat Siem Reap Cambodia",

    "Dubai": "Dubai Burj Khalifa skyline UAE",

    "Paris": "Paris Eiffel Tower France",

    "Rome": "Rome Colosseum Italy",

    "Barcelona": "Barcelona Sagrada Familia Spain",

    "Amsterdam": "Amsterdam canals Netherlands",

    "Prague": "Prague Charles Bridge Czech Republic",

    "Interlaken": "Interlaken Swiss Alps Switzerland",

    "New York": "New York Manhattan skyline Statue of Liberty",

    "Vancouver": "Vancouver Canada skyline mountains",

    "Rio de Janeiro": "Rio de Janeiro Christ the Redeemer Brazil",

    "Cape Town": "Cape Town Table Mountain South Africa",

    "Istanbul": "Istanbul Hagia Sophia Bosphorus Turkey"
}


# =====================================================
# AUTOMATIC DESTINATION IMAGE FETCHING
# =====================================================

def fetch_destination_image(destination_name, country=""):
    """
    Search Wikimedia Commons for a relevant destination image.

    Returns a thumbnail URL or None if no suitable image
    is found.
    """

    search_term = IMAGE_SEARCH_TERMS.get(
        destination_name,
        f"{destination_name} {country} landmark"
    )

    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": f"filetype:bitmap {search_term}",
        "gsrnamespace": 6,
        "gsrlimit": 10,
        "prop": "imageinfo",
        "iiprop": "url|mime",
        "iiurlwidth": 1000,
        "format": "json"
    }

    url = (
        "https://commons.wikimedia.org/w/api.php?"
        + urlencode(params)
    )

    try:

        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": (
                    "WayfinderTravelPlanner/1.0 "
                    "(destination image lookup)"
                )
            }
        )

        with urllib.request.urlopen(
            req,
            timeout=12
        ) as response:

            data = json.load(response)

        pages = data.get(
            "query", {}
        ).get(
            "pages", {}
        )

        # Prefer JPEG, PNG or WebP photographs.
        for page in pages.values():

            image_info = page.get("imageinfo", [])

            if not image_info:
                continue

            image = image_info[0]

            mime = image.get("mime", "")

            if mime not in (
                "image/jpeg",
                "image/png",
                "image/webp"
            ):
                continue

            image_url = (
                image.get("thumburl")
                or image.get("url")
            )

            if image_url:

                print(
                    f"Image found for {destination_name}: "
                    f"{page.get('title', '')}"
                )

                return image_url

    except Exception as exc:

        print(
            f"Image search failed for "
            f"{destination_name}: {exc}"
        )

    return None


def populate_destination_images(conn):
    """
    Find and save images for destinations with missing image URLs.

    Existing image URLs are preserved.
    """

    destinations = conn.execute(
        """
        SELECT id, name, country, image_url
        FROM destinations
        """
    ).fetchall()

    missing = [
        dict(destination)
        for destination in destinations
        if not destination["image_url"]
    ]

    if not missing:

        print(
            "All destinations already have image URLs."
        )

        return

    print(
        f"Searching images for {len(missing)} destinations..."
    )

    def search_one(destination):

        image_url = fetch_destination_image(
            destination["name"],
            destination["country"]
        )

        return (
            destination["id"],
            destination["name"],
            image_url
        )

    updated = 0

    with ThreadPoolExecutor(max_workers=6) as executor:

        results = executor.map(
            search_one,
            missing
        )

        for destination_id, name, image_url in results:

            if not image_url:

                print(
                    "No image found for:",
                    name
                )

                continue

            conn.execute(
                """
                UPDATE destinations
                SET image_url=?
                WHERE id=?
                  AND (
                    image_url IS NULL
                    OR image_url=''
                  )
                """,
                (
                    image_url,
                    destination_id
                )
            )

            updated += 1

    conn.commit()

    print(
        f"Destination image update completed: "
        f"{updated}/{len(missing)} images saved."
    )


# =====================================================
# DATABASE SEEDING
# =====================================================

def seed_database(conn):
    """
    Insert missing destinations and attractions.

    Existing users and saved trips are preserved.
    Existing destination and attraction records are
    not duplicated.
    """

    destination_ids = {}

    print("Checking destination database...")

    # -----------------------------------------------
    # Insert or find destinations
    # -----------------------------------------------

    for destination in seed_data.DESTINATIONS:

        name = destination[0]
        country = destination[1]

        existing = conn.execute(
            """
            SELECT id
            FROM destinations
            WHERE name=? AND country=?
            """,
            (name, country)
        ).fetchone()

        if existing:

            destination_id = existing["id"]

        else:

            cursor = conn.execute(
                """
                INSERT INTO destinations
                (
                    name,
                    country,
                    description,
                    climate,
                    best_months,
                    cost_tier,
                    interests,
                    lat,
                    lon,
                    image_url
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    destination[0],
                    destination[1],
                    destination[2],
                    destination[3],
                    json.dumps(destination[4]),
                    destination[5],
                    serialize_value(destination[6]),
                    destination[7],
                    destination[8],
                    ""
                )
            )

            destination_id = cursor.lastrowid

            print("Added destination:", name)

        destination_ids[name] = destination_id

    # -----------------------------------------------
    # Insert missing attractions
    # -----------------------------------------------

    print("Checking attraction database...")

    added_attractions = 0

    for attraction in seed_data.ATTRACTIONS:

        destination_index = attraction[0]

        if not 0 <= destination_index < len(
            seed_data.DESTINATIONS
        ):

            raise ValueError(
                f"Invalid destination index: "
                f"{destination_index}"
            )

        destination = seed_data.DESTINATIONS[
            destination_index
        ]

        destination_name = destination[0]

        destination_id = destination_ids[
            destination_name
        ]

        attraction_name = attraction[1]

        existing = conn.execute(
            """
            SELECT id
            FROM attractions
            WHERE destination_id=? AND name=?
            """,
            (
                destination_id,
                attraction_name
            )
        ).fetchone()

        if existing:
            continue

        values = list(attraction[1:])

        if len(values) > 2:
            values[2] = serialize_value(values[2])

        conn.execute(
            """
            INSERT INTO attractions
            (
                destination_id,
                name,
                description,
                interests,
                lat,
                lon,
                fee,
                best_time,
                visit_hours
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (destination_id,) + tuple(values)
        )

        added_attractions += 1

    conn.commit()

    print("Database seeding completed!")

    print(
        "Total destinations:",
        len(destination_ids)
    )

    print(
        "New attractions added:",
        added_attractions
    )


# =====================================================
# DATABASE INITIALIZATION
# =====================================================

def init_db():

    schema_filename = (
        "schema_sqlite.sql"
        if DB_ENGINE == "sqlite"
        else "schema.sql"
    )

    schema_path = os.path.join(
        BASE_DIR,
        schema_filename
    )

    if not os.path.exists(schema_path):

        raise FileNotFoundError(
            f"Database schema not found: {schema_path}"
        )

    if DB_ENGINE == "sqlite":

        os.makedirs(
            os.path.dirname(SQLITE_PATH) or BASE_DIR,
            exist_ok=True
        )

        conn = sqlite3.connect(SQLITE_PATH)

        try:

            conn.execute(
                "PRAGMA foreign_keys = ON"
            )

            with open(
                schema_path,
                encoding="utf-8"
            ) as file:

                conn.executescript(file.read())

            conn.commit()

        finally:
            conn.close()

    else:

        connection = connect_db()

        try:

            with open(
                schema_path,
                encoding="utf-8"
            ) as file:

                schema = file.read()

            statements = [
                statement.strip()
                for statement in schema.split(";")
                if statement.strip()
            ]

            for statement in statements:
                connection.execute(statement)

            connection.commit()

        finally:
            connection.close()

    # -----------------------------------------------
    # Seed selected database
    # -----------------------------------------------

    connection = connect_db()

    try:

        seed_database(connection)

        # Automatically populate missing images.
        #populate_destination_images(connection)

    finally:
        connection.close()


# =====================================================
# DATABASE HELPERS
# =====================================================

def rows(query, params=()):

    result = db().execute(
        query,
        params
    ).fetchall()

    records = [
        dict(row)
        for row in result
    ]

    for record in records:

        for key, value in record.items():

            if isinstance(value, Decimal):
                record[key] = float(value)

    return records


def dest_list():

    destinations = rows(
        """
        SELECT *
        FROM destinations
        ORDER BY name
        """
    )

    for destination in destinations:

        destination["best_months"] = parse_json(
            destination.get("best_months"),
            []
        )

        if not isinstance(
            destination["best_months"],
            list
        ):

            destination["best_months"] = []

    return destinations


def err(message, code=400):

    return jsonify({
        "error": message
    }), code


# =====================================================
# AUTHENTICATION
# =====================================================

def auth(f):

    @wraps(f)
    def wrapper(*args, **kwargs):

        authorization = request.headers.get(
            "Authorization", ""
        )

        token = ""

        if authorization.lower().startswith("bearer "):
            token = authorization[7:].strip()

        user = (
            db().execute(
                "SELECT * FROM users WHERE token=?",
                (token,)
            ).fetchone()
            if token else None
        )

        if not user:
            return err("Please log in.", 401)

        g.user = user

        return f(*args, **kwargs)

    return wrapper


# =====================================================
# HEALTH API
# =====================================================

@app.get("/api/health")
def health():

    db().execute(
        "SELECT 1"
    ).fetchone()

    return jsonify({
        "status": "ok",
        "database": DB_ENGINE,
        "destinations": len(dest_list())
    })


# =====================================================
# REGISTER API
# =====================================================

@app.post("/api/register")
def register():

    j = request.get_json(silent=True) or {}

    name = str(
        j.get("name") or ""
    ).strip()

    email = str(
        j.get("email") or ""
    ).strip().lower()

    password = j.get("password") or ""

    if not isinstance(password, str):
        return err("Invalid password.")

    if (
        not name
        or len(name) > 120
        or not email
        or "@" not in email
        or len(email) > 254
        or len(password) < 6
    ):

        return err(
            "Enter a name, a valid email and "
            "a password of 6+ characters."
        )

    existing = db().execute(
        "SELECT 1 FROM users WHERE email=?",
        (email,)
    ).fetchone()

    if existing:
        return err(
            "That email is already registered.",
            409
        )

    token = secrets.token_hex(24)

    try:

        db().execute(
            """
            INSERT INTO users
            (
                name,
                email,
                password_hash,
                token
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                name,
                email,
                generate_password_hash(password),
                token
            )
        )

        db().commit()

    except Exception:

        db().rollback()

        return err(
            "Unable to create account. Please try again.",
            500
        )

    return jsonify({
        "token": token,
        "name": name,
        "email": email
    }), 201


# =====================================================
# LOGIN API
# =====================================================

@app.post("/api/login")
def login():

    j = request.get_json(silent=True) or {}

    email = str(
        j.get("email") or ""
    ).strip().lower()

    password = j.get("password") or ""

    if not isinstance(password, str) or not email:
        return err("Enter your email and password.")

    user = db().execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    ).fetchone()

    if not user or not check_password_hash(
        user["password_hash"],
        password
    ):

        return err(
            "Email or password is incorrect.",
            401
        )

    token = secrets.token_hex(24)

    db().execute(
        """
        UPDATE users
        SET token=?
        WHERE id=?
        """,
        (
            token,
            user["id"]
        )
    )

    db().commit()

    return jsonify({
        "token": token,
        "name": user["name"],
        "email": user["email"]
    })


# =====================================================
# ALL DESTINATIONS API
# =====================================================

@app.get("/api/destinations")
def destinations():

    query = request.args.get(
        "q", ""
    ).strip().lower()

    all_destinations = dest_list()

    if not query:
        return jsonify(all_destinations)

    filtered = []

    for destination in all_destinations:

        searchable = " ".join([
            str(destination.get("name") or ""),
            str(destination.get("country") or ""),
            str(destination.get("interests") or "")
        ]).lower()

        if query in searchable:
            filtered.append(destination)

    return jsonify(filtered)


# =====================================================
# AI DESTINATION RECOMMENDATION API
# =====================================================

@app.post("/api/recommend")
def recommendations():

    j = request.get_json(silent=True) or {}

    try:

        budget = float(
            j.get("budget_per_day", 0)
        )

        if budget <= 0:
            raise ValueError

        limit = int(
            j.get("limit", 6)
        )

        if not 1 <= limit <= 30:
            raise ValueError

        month = j.get("month")

        if month is not None:

            month = int(month)

            if not 1 <= month <= 12:
                raise ValueError

    except (ValueError, TypeError):

        return err(
            "Enter a valid daily budget, month "
            "and recommendation limit."
        )

    climate = j.get("climate") or None

    interests = j.get("interests", [])

    if not isinstance(interests, list):
        return err("Interests must be a list.")

    all_destinations = dest_list()

    results = engine.recommend(
        all_destinations,
        interests,
        budget,
        month,
        climate,
        limit=limit
    )

    return jsonify(results)


# =====================================================
# WEATHER API
# =====================================================

def weather(lat, lon):

    try:

        url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}"
            f"&longitude={lon}"
            "&daily=temperature_2m_max,temperature_2m_min,"
            "precipitation_probability_max"
            "&timezone=auto&forecast_days=7"
        )

        with urllib.request.urlopen(
            url,
            timeout=5
        ) as response:

            data = json.load(response)

            return data.get("daily")

    except Exception as exc:

        print(
            "Weather API error:",
            exc
        )

        return None


@app.get("/api/weather")
def weather_ep():

    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if lat is None or lon is None:
        return err(
            "Latitude and longitude are required."
        )

    try:

        lat = float(lat)
        lon = float(lon)

        if not (
            -90 <= lat <= 90
            and -180 <= lon <= 180
        ):

            raise ValueError

    except (ValueError, TypeError):

        return err("Invalid coordinates.")

    result = weather(lat, lon)

    if result:
        return jsonify(result)

    return err(
        "Weather service unavailable.",
        502
    )


# =====================================================
# DYNAMIC ITINERARY API
# =====================================================

@app.post("/api/itinerary")
def itinerary():

    j = request.get_json(silent=True) or {}

    try:

        days = int(j["days"])

        travelers = int(
            j.get("travelers", 1)
        )

        destination_id = int(
            j["destination_id"]
        )

        if not 1 <= days <= 14:
            raise ValueError

        if not 1 <= travelers <= 20:
            raise ValueError

    except (ValueError, TypeError, KeyError):

        return err(
            "Choose a destination, 1-14 days "
            "and 1-20 travelers."
        )

    destination = next(
        (
            d for d in dest_list()
            if int(d["id"]) == destination_id
        ),
        None
    )

    if not destination:
        return err(
            "Destination not found.",
            404
        )

    attractions = rows(
        """
        SELECT *
        FROM attractions
        WHERE destination_id=?
        """,
        (destination_id,)
    )

    interests = j.get("interests", [])

    if not isinstance(interests, list):
        return err("Interests must be a list.")

    plan = engine.build_itinerary(
        attractions,
        interests,
        days
    )

    used = [
        slot["attraction"]
        for day in plan
        for slot in day["slots"]
    ]

    budget = engine.estimate_budget(
        destination["cost_tier"],
        days,
        travelers,
        used
    )

    total_distance = round(
        sum(
            day["distance_km"]
            for day in plan
        ),
        1
    )

    return jsonify({

        "destination": destination,

        "days": plan,

        "total_km": total_distance,

        "budget": budget,

        "travelers": travelers,

        "weather": weather(
            destination["lat"],
            destination["lon"]
        )

    })


# =====================================================
# ROUTE OPTIMIZATION API
# =====================================================

@app.post("/api/route")
def route():

    j = request.get_json(silent=True) or {}

    points = j.get("points", [])

    if not isinstance(points, list) or len(points) < 2:
        return err("Select at least two places.")

    try:

        coordinates = [
            (
                float(point["lat"]),
                float(point["lon"])
            )
            for point in points
        ]

        if any(
            not (
                -90 <= lat <= 90
                and -180 <= lon <= 180
            )
            for lat, lon in coordinates
        ):

            raise ValueError

    except (KeyError, TypeError, ValueError):

        return err(
            "Each place must include valid latitude "
            "and longitude."
        )

    order = engine.optimize_route(coordinates)

    original_distance = engine.route_length(
        list(range(len(points))),
        coordinates
    )

    optimized_distance = engine.route_length(
        order,
        coordinates
    )

    legs = [
        round(
            engine.haversine(
                coordinates[order[i]],
                coordinates[order[i + 1]]
            ),
            1
        )
        for i in range(len(order) - 1)
    ]

    return jsonify({

        "order": [
            points[i] for i in order
        ],

        "distance_km": round(
            optimized_distance,
            1
        ),

        "original_km": round(
            original_distance,
            1
        ),

        "legs": legs

    })


# =====================================================
# SAVED TRIPS API
# =====================================================

@app.get("/api/trips")
@auth
def trips():

    saved_trips = rows(
        """
        SELECT *
        FROM trips
        WHERE user_id=?
        ORDER BY id DESC
        """,
        (g.user["id"],)
    )

    for trip in saved_trips:

        trip["payload"] = parse_json(
            trip.get("payload"),
            {}
        )

    return jsonify(saved_trips)


@app.post("/api/trips")
@auth
def save_trip():

    j = request.get_json(silent=True) or {}

    if not isinstance(j, dict):
        return err("Invalid trip data.")

    if (
        "payload" not in j
        or j["payload"] is None
    ):

        return err("Nothing to save.")

    title = str(
        j.get("title") or "Untitled trip"
    ).strip()

    if not title:
        title = "Untitled trip"

    if len(title) > 180:
        return err(
            "Trip title must be 180 characters or fewer."
        )

    try:

        db().execute(
            """
            INSERT INTO trips
            (
                user_id,
                title,
                payload
            )
            VALUES (?, ?, ?)
            """,
            (
                g.user["id"],
                title,
                json.dumps(j["payload"])
            )
        )

        db().commit()

    except Exception:

        db().rollback()

        return err(
            "Unable to save trip. Please try again.",
            500
        )

    return jsonify({
        "ok": True
    }), 201


@app.delete("/api/trips/<int:i>")
@auth
def del_trip(i):

    db().execute(
        """
        DELETE FROM trips
        WHERE id=? AND user_id=?
        """,
        (
            i,
            g.user["id"]
        )
    )

    db().commit()

    return jsonify({
        "ok": True
    })


# =====================================================
# HOME API
# =====================================================

@app.get("/")
def home():

    return jsonify({

        "message": "Wayfinder AI Travel Planner API",

        "status": "ok",

        "health": "/api/health",

        "destinations": "/api/destinations",

        "recommendations": "/api/recommend",

        "itinerary": "/api/itinerary",

        "route": "/api/route",

        "total_destinations": len(dest_list())

    }), 200


# =====================================================
# START APPLICATION
# =====================================================

# Initialize database and insert missing seed records.
# Missing destination images are also fetched automatically.

init_db()


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv(
            "FLASK_DEBUG",
            "false"
        ).lower() == "true"
    )
