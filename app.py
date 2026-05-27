from fastapi import FastAPI
from celery import Celery
from ai_service import security_ai
from email_service import send_alert
from rich.console import Console
from rich.table import Table
import json
import os


app = FastAPI()

console = Console()

celery_app = Celery(
    "tasks",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0"
)

ALERT_FILE = "data/alerts.json"

if not os.path.exists("data"):
    os.mkdir("data")

if not os.path.exists(ALERT_FILE):
    with open(ALERT_FILE, "w") as f:
        json.dump([], f)


@celery_app.task
def analyze_security(data):

    result = security_ai.analyze(data)

    alert = {
        "sensor": data["sensor"],
        "value": data["value"],
        "score": result["score"],
        "level": result["level"]
    }

    with open(ALERT_FILE) as f:
        alerts = json.load(f)

    alerts.append(alert)

    with open(ALERT_FILE, "w") as f:
        json.dump(alerts, f, indent=4)

    display(alert)

    # Send email only for dangerous alerts
    if result["score"] >= 70:

        send_alert(
            data["sensor"],
            data["value"],
            result["score"],
            result["level"]
        )

    return alert


def display(data):

    table = Table(title="Security Monitor")

    table.add_column("Sensor")
    table.add_column("Value")
    table.add_column("Threat Score")
    table.add_column("Status")

    table.add_row(
        str(data["sensor"]),
        str(data["value"]),
        str(data["score"]),
        data["level"]
    )

    console.print(table)


@app.get("/")
def home():
    return {"message":"Security System Running"}


@app.get("/alerts")
def get_alerts():

    with open(ALERT_FILE) as f:
        return json.load(f)


@app.get("/health")
def health():
    return {"status":"running"}