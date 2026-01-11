from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
import math
from ai.gemini_ai import chat_with_gemini

# ===============================
# APP INITIALIZATION
# ===============================
app = FastAPI()

# ===============================
# CORS CONFIGURATION (VERY IMPORTANT)
# ===============================
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===============================
# LOAD PLACES DATA
# ===============================
with open("data/places.json", "r") as f:
    PLACES = json.load(f)

# ===============================
# DISTANCE CALCULATION (HAVERSINE)
# ===============================
def distance_km(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )

    return round(R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)), 1)

# ===============================
# TRAVEL MODE & COST LOGIC
# ===============================
def travel_info(distance):
    if distance < 5:
        return "Walk / Bus", "₹0–₹30"
    elif distance < 20:
        return "Bus / Bike / Metro", "₹50–₹150"
    elif distance < 100:
        return "Bus / Train", "₹200–₹500"
    else:
        return "Train", "₹500+"

# ===============================
# PLACE SUGGESTION API
# ===============================
@app.post("/suggest")
def suggest_places(data: dict):
    user_lat = data["lat"]
    user_lon = data["lon"]

    results = []

    for place in PLACES:
        dist = distance_km(
            user_lat,
            user_lon,
            place["coordinates"][1],
            place["coordinates"][0]
        )

        mode, cost = travel_info(dist)

        results.append({
            "name": place["name"],
            "category": place["category"],
            "distance": dist,
            "travel_mode": mode,
            "cost": cost,
            "coordinates": place["coordinates"]
        })

    return {"places": results}

# ===============================
# AI CHAT API (REAL GEMINI CHAT)
# ===============================
@app.post("/chat")
def chat(data: dict):
    try:
        reply = chat_with_gemini(
            user_message=data["message"],
            places=PLACES
        )
        return {"reply": reply}

    except Exception as e:
        print("Gemini error:", e)
        return {
            "reply": (
                "I can help you with travel planning, routes, transport options, "
                "and nearby places. Please try asking again."
            )
        }
