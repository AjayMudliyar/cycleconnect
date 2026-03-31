from flask import Flask, render_template, jsonify

app = Flask(__name__)
application = app

# ── Hardcoded Data ─────────────────────────────────────────────────────────────

STATS = {
    "active_cyclists": "12K+",
    "rides_this_week": 840,
    "cities_covered": 94,
}

RIDES = [
    {
        "id": 1,
        "title": "Morning Espresso Spin",
        "route": "Westside Park → Riverview",
        "difficulty": "Easy",
        "distance_km": 28,
        "date": "Sat 7:00 AM",
        "pace_kmh": 22,
        "elevation_m": 180,
        "emoji": "🌲",
        "photo_class": "photo-1",
        "diff_class": "diff-easy",
        "riders": ["😊", "🧢", "🤓"],
        "extra_riders": 5,
    },
    {
        "id": 2,
        "title": "Hill Crusher Challenge",
        "route": "Alpine Pass → Summit Peak",
        "difficulty": "Hard",
        "distance_km": 65,
        "date": "Sun 6:00 AM",
        "pace_kmh": 28,
        "elevation_m": 1240,
        "emoji": "🏔️",
        "photo_class": "photo-2",
        "diff_class": "diff-hard",
        "riders": ["💪", "🏅"],
        "extra_riders": 2,
    },
    {
        "id": 3,
        "title": "Coastal Sunset Cruise",
        "route": "Harbor Front → North Beach",
        "difficulty": "Medium",
        "distance_km": 44,
        "date": "Fri 5:30 PM",
        "pace_kmh": 25,
        "elevation_m": 320,
        "emoji": "🌊",
        "photo_class": "photo-3",
        "diff_class": "diff-med",
        "riders": ["🌅", "🚴", "🎯"],
        "extra_riders": 9,
    },
]

CYCLISTS = [
    {
        "id": 1,
        "name": "Alex Müller",
        "location": "Berlin, DE",
        "avatar": "🚴",
        "tags": ["Road", "Early Bird", "Endurance"],
        "rides_count": 147,
        "km_this_year": "4,820",
    },
    {
        "id": 2,
        "name": "Sarah Kim",
        "location": "Zürich, CH",
        "avatar": "🏔️",
        "tags": ["MTB", "Weekend", "Gravel"],
        "rides_count": 89,
        "km_this_year": "2,340",
    },
    {
        "id": 3,
        "name": "Marco T.",
        "location": "Milan, IT",
        "avatar": "🌊",
        "tags": ["Commuter", "Casual"],
        "rides_count": 212,
        "km_this_year": "1,890",
    },
    {
        "id": 4,
        "name": "Priya S.",
        "location": "Amsterdam, NL",
        "avatar": "⚡",
        "tags": ["Racing", "Coach", "Criterium"],
        "rides_count": 310,
        "km_this_year": "9,100",
    },
]

FEATURES = [
    {
        "icon": "📍",
        "title": "Hyperlocal Matching",
        "description": "Find riders in your exact neighbourhood. No more riding alone.",
    },
    {
        "icon": "📊",
        "title": "Ride Stats & Leaderboards",
        "description": "Log every ride, track your progress, and compete with friends.",
    },
    {
        "icon": "💬",
        "title": "Group Chat & Planning",
        "description": "Built-in messaging to coordinate rides and share route updates in real time.",
    },
]

STEPS = [
    {
        "number": "01",
        "title": "Create Your Profile",
        "description": "Set your skill level, preferred terrain, weekly availability and the types of rides you enjoy — solo, group, or competitive.",
        "active": True,
    },
    {
        "number": "02",
        "title": "Browse Nearby Rides",
        "description": "Explore our live map of upcoming rides in your city. Filter by distance, difficulty, date, or group size.",
        "active": False,
    },
    {
        "number": "03",
        "title": "Join or Host a Ride",
        "description": "RSVP to existing rides or create your own. Define the route, pace, and meeting point in seconds.",
        "active": False,
    },
    {
        "number": "04",
        "title": "Ride & Connect",
        "description": "Meet your crew, ride together, share your stats, and build lasting friendships with fellow enthusiasts.",
        "active": False,
    },
]

NAV_LINKS = [
    {"label": "How it works", "href": "#how"},
    {"label": "Find Rides",   "href": "#rides"},
    {"label": "Community",    "href": "#community"},
]

FOOTER = {
    "product_links": ["Find Rides", "Host a Ride", "Route Planner", "Leaderboards"],
    "community_links": ["Forums", "Events", "Clubs", "Blog"],
    "company_links": ["About", "Careers", "Privacy", "Terms"],
    "copyright": "© 2025 CycleConnect. All rights reserved. Built for riders, by riders.",
}

# ── Routes ─────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Render the main landing page."""
    return render_template(
        "index.html",
        stats=STATS,
        rides=RIDES,
        cyclists=CYCLISTS,
        features=FEATURES,
        steps=STEPS,
        nav_links=NAV_LINKS,
        footer=FOOTER,
    )


@app.route("/api/rides")
def api_rides():
    """Return all rides as JSON."""
    return jsonify({"rides": RIDES})


@app.route("/api/rides/<int:ride_id>")
def api_ride_detail(ride_id):
    """Return a single ride by ID as JSON."""
    ride = next((r for r in RIDES if r["id"] == ride_id), None)
    if ride is None:
        return jsonify({"error": "Ride not found"}), 404
    return jsonify(ride)


@app.route("/api/cyclists")
def api_cyclists():
    """Return all cyclist profiles as JSON."""
    return jsonify({"cyclists": CYCLISTS})


@app.route("/api/stats")
def api_stats():
    """Return platform stats as JSON."""
    return jsonify(STATS)


# ── Entry Point ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run()
