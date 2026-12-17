
from flask import Flask, render_template, request, jsonify
from datetime import date

app = Flask(__name__)


# Display the homepage
@app.route("/")
def home():
    return render_template("index.html")


# Generate a travel plan
@app.route("/plan", methods=["POST"])
def plan_trip():

    details = request.get_json(silent=True) or {}

    try:
        destination = details.get("destination", "").strip()
        starting_point = details.get("starting_point", "").strip()
        travel_date = details.get("travel_date", "")
        duration = int(details.get("duration", 0))
        travellers = int(details.get("travellers", 0))
        budget = float(details.get("budget", 0))
        interests = details.get("interests", [])
        transport = details.get("transport", "")
        stay = details.get("stay", "")
        food = details.get("food", "")

        # Validate the information
        if not all([destination, starting_point, travel_date,
                    transport, stay, food]):
            return jsonify({"error": "Please fill in all required details."}), 400

        if duration < 1 or duration > 30:
            return jsonify({"error": "Travel duration must be between 1 and 30 days."}), 400

        if travellers < 1 or travellers > 50 or budget <= 0:
            return jsonify({"error": "Please enter a valid number of travellers and budget."}), 400

        selected_date = date.fromisoformat(travel_date)

        if selected_date < date.today():
            return jsonify({"error": "Please select today or a future travel date."}), 400

        # Estimate how the total budget can be divided
        transport_cost = budget * 0.30
        accommodation_cost = budget * 0.35
        food_cost = budget * 0.25
        sightseeing_cost = budget * 0.10

        # Calculate per-person budget
        per_person = budget / travellers

        # Create a basic day-wise outline
        itinerary = ""

        for day in range(1, duration + 1):
            itinerary += (
                f"\nDay {day}: Explore {destination}.\n"
                "Visit popular attractions, enjoy local food "
                "and explore the surrounding area.\n"
            )

        # Prepare the travel plan
        travel_plan = f"""
YOUR ROAMLY TRAVEL PLAN

Destination: {destination}
Starting location: {starting_point}
Travel date: {travel_date}
Duration: {duration} days
Travellers: {travellers}

YOUR PREFERENCES

Interests: {", ".join(interests) if interests else "No specific preference"}
Transport: {transport}
Accommodation: {stay}
Food: {food}

ESTIMATED BUDGET

Total budget: ₹{budget:,.2f}
Budget per person: ₹{per_person:,.2f}

Transport: ₹{transport_cost:,.2f}
Accommodation: ₹{accommodation_cost:,.2f}
Food: ₹{food_cost:,.2f}
Sightseeing: ₹{sightseeing_cost:,.2f}

DAY-WISE TRAVEL OUTLINE
{itinerary}

IMPORTANT:
These are preliminary budget allocations, not live prices.
Actual expenses depend on transport fares, hotel rates,
food choices and sightseeing tickets.

Specific attractions, restaurants and accommodation
recommendations will be added in the next development step.
"""

        return jsonify({"plan": travel_plan})

    except (ValueError, TypeError):
        return jsonify({"error": "Please enter valid travel details."}), 400


# Chatbot response
@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    user_message = data.get("message", "").lower().strip()

    if not user_message:
        return jsonify({"reply": "Please enter a question!"}), 400

    if "hello" in user_message or "hi" in user_message:
        reply = "Hello! Welcome to Roamly. How can I help with your trip?"

    elif "budget" in user_message or "cost" in user_message:
        reply = "Your travel budget is divided into transport, accommodation, food and sightseeing. Actual prices may vary."

    elif "food" in user_message or "restaurant" in user_message:
        reply = "I can help you explore food options at your destination. Specific recommendations are coming soon!"

    elif "hotel" in user_message or "stay" in user_message:
        reply = "I can help you plan your accommodation. Specific hotel recommendations are coming soon!"

    elif "places" in user_message or "visit" in user_message:
        reply = "Tell me your destination and interests so we can explore suitable attractions!"

    else:
        reply = "I'm here to help! Ask me about your destination, budget, food or accommodation."

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run()
