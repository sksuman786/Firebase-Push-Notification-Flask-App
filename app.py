from flask import Flask, request, jsonify
import firebase_admin
from firebase_admin import credentials, messaging

app = Flask(__name__)

# Load key from file
cred = credentials.Certificate("service_json.json")
firebase_admin.initialize_app(cred)

@app.route("/send", methods=["POST"])
def send():
    token = request.json.get("token")
    title = request.json.get("title")
    body = request.json.get("body")

    if not token:
        return jsonify({"error": "token missing"}), 400

    msg = messaging.Message(
        notification=messaging.Notification(title=title, body=body),
        token=token,
    )

    try:
        resp = messaging.send(msg)
        return jsonify({"success": True, "id": resp})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route("/")
def home():
    return "OK"

app.run(port=8000)
