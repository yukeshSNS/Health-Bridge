from flask import Flask, render_template, request, redirect, url_for
import requests

app = Flask(__name__)

# --- Base44 API Settings ---
BASE_URL = "https://app.base44.com/api"
API_KEY = "06f4f4605ae34c9090cbb2ce23595d22"
APP_ID = "695e1b769417e1d4b2286c80"

headers = {
    "api_key": API_KEY,
    "Content-Type": "application/json"
}

# --- Helper Functions ---
def get_entities(entity_name):
    url = f"{BASE_URL}/apps/{APP_ID}/entities/{entity_name}"
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

def update_entity(entity_name, entity_id, update_data):
    url = f"{BASE_URL}/apps/{APP_ID}/entities/{entity_name}/{entity_id}"
    response = requests.put(url, headers=headers, json=update_data)
    response.raise_for_status()
    return response.json()

# --- Dashboard Route ---
@app.route("/")
def dashboard():
    data = {
        "HealthReading": get_entities("HealthReading"),
        "Appointment": get_entities("Appointment"),
        "Medication": get_entities("Medication"),
        "MedicationLog": get_entities("MedicationLog"),
        "SymptomEntry": get_entities("SymptomEntry"),
        "Message": get_entities("Message"),
        "Conversation": get_entities("Conversation"),
        "ChronicRiskAssessment": get_entities("ChronicRiskAssessment")
    }
    return render_template("dashboard.html", data=data)

# --- Update Route ---
@app.route("/update/<entity_name>/<entity_id>", methods=["GET", "POST"])
def update(entity_name, entity_id):
    if request.method == "POST":
        update_data = {key: value for key, value in request.form.items()}
        update_entity(entity_name, entity_id, update_data)
        return redirect(url_for("dashboard"))
    else:
        entity = get_entities(entity_name)
        entity_record = next((e for e in entity if e["id"] == entity_id), None)
        return render_template("update.html", entity=entity_record, entity_name=entity_name)

if __name__ == "__main__":
    app.run(debug=True)
