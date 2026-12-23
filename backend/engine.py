
"""Wayfinder AI Travel Recommendation Engine.

Features:
1. Smart destination recommendations
2. Interest matching
3. Budget matching
4. Seasonal and detailed climate matching
5. Destination ranking
6. Budget estimation
7. Dynamic multi-day itinerary generation
8. Route optimization using Nearest Neighbour + 2-opt
"""

import math
import json

from seed_data import CLIMATE_DETAILS


# -------------------------------------------------
# CONSTANTS
# -------------------------------------------------

INTERESTS = [
    "heritage", "culture", "food", "nature", "adventure",
    "beaches", "shopping", "spirituality", "nightlife"
]

SLOTS = ["morning", "afternoon", "evening"]

DAILY_COST = {
    1: {"stay": 25, "food": 15, "transport": 8},
    2: {"stay": 60, "food": 30, "transport": 12},
    3: {"stay": 110, "food": 45, "transport": 18}
}


# -------------------------------------------------
# CLIMATE COMPATIBILITY
# -------------------------------------------------

CLIMATE_MAPPING = {
    "hot": ["hot"],
    "warm": ["hot", "mild", "tropical", "temperate"],
    "mild": ["mild", "temperate"],
    "temperate": ["temperate", "mild"],
    "cold": ["cold"],
    "freezing": ["cold"],

    "tropical": ["tropical"],
    "humid": ["tropical"],
    "rainy": ["tropical"],
    "dry": ["hot"],
    "desert": ["hot"],

    "coastal": ["tropical", "mild", "temperate"],
    "mountain": ["cold", "temperate"],
    "mediterranean": ["mild", "temperate"],
    "subtropical": ["hot", "tropical", "mild"]
}


def climate_compatibility(destination, requested_climate):
    """Calculate destination-specific climate compatibility."""

    requested_climate = str(
        requested_climate or ""
    ).lower().strip()

    if not requested_climate:
        return 0.7

    destination_name = str(
        destination.get("name", "")
    ).strip()

    destination_tags = {
        str(tag).lower()
        for tag in CLIMATE_DETAILS.get(destination_name, [])
    }

    # Exact detailed climate match
    if requested_climate in destination_tags:
        return 1.0

    # Broad climate compatibility fallback
    destination_climate = str(
        destination.get("climate", "")
    ).lower().strip()

    compatible_climates = CLIMATE_MAPPING.get(
        requested_climate,
        [requested_climate]
    )

    if destination_climate in compatible_climates:
        return 0.7

    return 0.3


# -------------------------------------------------
# DISTANCE CALCULATION
# -------------------------------------------------

def haversine(a, b):
    """Calculate distance between two latitude/longitude points in km."""

    la1, lo1, la2, lo2 = map(
        math.radians,
        [a[0], a[1], b[0], b[1]]
    )

    h = (
        math.sin((la2 - la1) / 2) ** 2
        + math.cos(la1) * math.cos(la2)
        * math.sin((lo2 - lo1) / 2) ** 2
    )

    h = max(0, min(1, h))

    return 6371 * 2 * math.asin(math.sqrt(h))


# -------------------------------------------------
# HELPER FUNCTIONS
# -------------------------------------------------

def normalize_interests(interests):
    """Convert interests into a clean lowercase set."""

    if isinstance(interests, str):
        interests = interests.split(",")

    return {
        str(item).strip().lower()
        for item in (interests or [])
        if str(item).strip()
    }


def destination_interests(destination):
    """Get destination interests as a set."""

    return normalize_interests(
        destination.get("interests", "")
    )


def parse_months(value):
    """Support list, JSON string, or comma-separated month values."""

    if isinstance(value, list):
        try:
            return {
                int(x) for x in value
                if str(x).strip()
            }
        except (ValueError, TypeError):
            return set()

    if isinstance(value, str):
        try:
            parsed = json.loads(value)

            if isinstance(parsed, list):
                return {
                    int(x) for x in parsed
                    if str(x).strip()
                }

        except (ValueError, TypeError):
            pass

        try:
            return {
                int(x.strip())
                for x in value.split(",")
                if x.strip()
            }

        except (ValueError, TypeError):
            return set()

    return set()


def get_daily_cost(destination):
    """Calculate estimated daily cost based on destination tier."""

    try:
        tier = int(destination.get("cost_tier", 1))
    except (ValueError, TypeError):
        tier = 1

    costs = DAILY_COST.get(tier, DAILY_COST[1])

    return sum(costs.values())


def safe_coordinates(attraction):
    """Return valid coordinates for distance calculations."""

    try:
        lat = float(attraction.get("lat", 0) or 0)
        lon = float(attraction.get("lon", 0) or 0)

        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            return 0.0, 0.0

        return lat, lon

    except (ValueError, TypeError):
        return 0.0, 0.0


def get_best_time(attraction):
    """Return a valid attraction visit time."""

    value = str(
        attraction.get("best_time", "morning")
    ).lower().strip()

    return value if value in SLOTS else "morning"


def safe_number(value, default=0):
    """Convert a value into a safe float."""

    try:
        return float(value)
    except (ValueError, TypeError):
        return default


# -------------------------------------------------
# FEATURE 1: AI DESTINATION RECOMMENDATIONS
# -------------------------------------------------

def recommend(
    dests,
    interests,
    budget_per_day,
    month=None,
    climate=None,
    limit=6
):
    """
    Rank destinations using weighted matching.

    Interest similarity: 45%
    Budget compatibility: 30%
    Seasonal compatibility: 15%
    Climate compatibility: 10%
    """

    want = normalize_interests(interests)
    results = []

    budget = max(
        safe_number(budget_per_day),
        0
    )

    try:
        selected_month = int(month) if month else None

        if selected_month not in range(1, 13):
            selected_month = None

    except (ValueError, TypeError):
        selected_month = None

    for destination in dests:

        # 1. Interest matching
        have = destination_interests(destination)

        if want:
            overlap = len(want & have) / len(want)
        else:
            overlap = 0.5

        # 2. Budget matching
        cost = get_daily_cost(destination)

        if budget <= 0:
            fit = 0.5

        elif cost <= budget:
            fit = 1.0

        else:
            fit = max(0, budget / cost)

        # 3. Seasonal matching
        best_months = parse_months(
            destination.get("best_months", [])
        )

        if selected_month is None:
            season = 0.7

        else:
            season = (
                1.0 if selected_month in best_months else 0.4
            )

        # 4. Detailed climate matching
        climate_score = climate_compatibility(
            destination,
            climate
        )

        # 5. Final weighted score
        score = round(
            100 * (
                0.45 * overlap
                + 0.30 * fit
                + 0.15 * season
                + 0.10 * climate_score
            ),
            1
        )

        matched = sorted(want & have)

        results.append({
            **destination,
            "score": score,
            "match_percentage": score,
            "est_daily_cost": cost,
            "matched": matched
        })

    # Highest matching destinations first
    results.sort(
        key=lambda x: (
            -x["score"],
            -len(x["matched"]),
            x["est_daily_cost"],
            str(x.get("name", "")).lower()
        )
    )

    try:
        limit = max(1, int(limit))
    except (ValueError, TypeError):
        limit = 6

    return results[:limit]


# -------------------------------------------------
# FEATURE 2: BUDGET ESTIMATION
# -------------------------------------------------

def estimate_budget(tier, days, travelers, attractions):
    """Estimate total trip cost."""

    try:
        tier = int(tier)
    except (ValueError, TypeError):
        tier = 1

    try:
        days = max(1, int(days))
    except (ValueError, TypeError):
        days = 1

    try:
        travelers = max(1, int(travelers))
    except (ValueError, TypeError):
        travelers = 1

    costs = DAILY_COST.get(tier, DAILY_COST[1])

    attraction_fees = sum(
        safe_number(a.get("fee", 0)) 
        for a in (attractions or [])
    ) * travelers

    budget = {
        key: value * days * travelers
        for key, value in costs.items()
    }

    budget["attractions"] = round(
        attraction_fees, 2
    )

    budget["total"] = round(
        sum(budget.values()), 2
    )

    budget["per_person"] = round(
        budget["total"] / travelers, 2
    )

    return budget


# -------------------------------------------------
# FEATURE 3: ROUTE OPTIMIZATION
# -------------------------------------------------

def route_length(order, points):
    """Calculate total distance of a route."""

    return sum(
        haversine(
            points[order[i]],
            points[order[i + 1]]
        )
        for i in range(len(order) - 1)
    )


def optimize_route(points, start=0):
    """
    Nearest Neighbour creates an initial route.
    2-opt improves the route by reducing travel distance.
    """

    n = len(points)

    if n <= 1:
        return list(range(n))

    try:
        start = int(start)
    except (ValueError, TypeError):
        start = 0

    start = max(0, min(start, n - 1))

    if n == 2:
        return [start, 1 - start]

    # Step 1: Nearest Neighbour
    order = [start]

    remaining = set(range(n)) - {start}

    while remaining:

        current = order[-1]

        next_point = min(
            remaining,
            key=lambda j: haversine(
                points[current],
                points[j]
            )
        )

        order.append(next_point)

        remaining.remove(next_point)

    # Step 2: 2-opt improvement
    improved = True

    while improved:

        improved = False

        for i in range(1, n - 1):

            for j in range(i + 1, n):

                new_order = (
                    order[:i]
                    + order[i:j + 1][::-1]
                    + order[j + 1:]
                )

                if (
                    route_length(new_order, points)
                    < route_length(order, points) - 1e-9
                ):
                    order = new_order
                    improved = True

    return order


# -------------------------------------------------
# FEATURE 4: DYNAMIC ITINERARY GENERATION
# -------------------------------------------------

def build_itinerary(
    attractions,
    interests,
    days,
    per_day=3
):
    """
    Creates a personalized multi-day itinerary.

    Attractions are selected using:
    1. Interest relevance
    2. Entrance fee

    Morning, afternoon and evening order is preserved.
    """

    try:
        days = max(1, int(days))
    except (ValueError, TypeError):
        days = 1

    try:
        per_day = max(1, int(per_day))
    except (ValueError, TypeError):
        per_day = 3

    want = normalize_interests(interests)

    if not attractions:
        return []

    # 1. Calculate attraction relevance
    def relevance(attraction):

        have = normalize_interests(
            attraction.get("interests", "")
        )

        if not want:
            return 0

        return len(want & have)

    # 2. Rank attractions
    ranked = sorted(
        attractions,
        key=lambda a: (
            -relevance(a),
            safe_number(a.get("fee", 0))
        )
    )

    # 3. Select attractions for the trip
    count = min(
        len(ranked),
        days * per_day
    )

    chosen = ranked[:count]
    spare = ranked[count:]

    # 4. Divide attractions into daily groups
    size = math.ceil(count / days)

    plan = []

    for day in range(days):

        items = chosen[
            day * size:(day + 1) * size
        ]

        if not items:
            continue

        # 5. Preserve chronological order
        items = sorted(
            items,
            key=lambda a: SLOTS.index(
                get_best_time(a)
            )
        )

        # 6. Calculate travel distances in visit order
        points = [
            safe_coordinates(a)
            for a in items
        ]

        legs = []

        for i in range(len(points) - 1):

            distance = haversine(
                points[i],
                points[i + 1]
            )

            legs.append(round(distance, 1))

        # 7. Create itinerary slots
        slots = []

        for i, attraction in enumerate(items):

            best_time = get_best_time(attraction)

            # Find nearby alternatives for the same time slot
            alternatives = sorted(
                [
                    a for a in spare
                    if get_best_time(a) == best_time
                ],
                key=lambda a: haversine(
                    safe_coordinates(a),
                    safe_coordinates(attraction)
                )
            )[:2]

            slots.append({
                "slot": best_time,
                "attraction": attraction,
                "km_from_previous": (
                    0 if i == 0 else legs[i - 1]
                ),
                "alternatives": alternatives
            })

        plan.append({
            "day": day + 1,
            "distance_km": round(sum(legs), 1),
            "slots": slots
        })

    return plan
