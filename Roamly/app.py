
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Chatbot response
@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"].lower()

    if "hello" in user_message or "hi" in user_message:
        reply = "Hello! Welcome to Roamly. Where would you like to travel?"

    elif "beach" in user_message:
        reply = "You can explore beautiful beaches in Visakhapatnam!"

    elif "nature" in user_message:
        reply = "Araku Valley is a wonderful choice for nature lovers!"

    elif "temple" in user_message:
        reply = "You can explore the famous temples of Tirupati!"

    else:
        reply = "I'd love to help! Tell me your budget, travel duration or interests."

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run()
