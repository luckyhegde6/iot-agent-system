from fastapi import FastAPI
from app.db import init_db
from app.mqtt_client import start_mqtt, get_latest_data, get_devices, get_alerts

app = FastAPI(
    title="IoT Agent System",
    description="Distributed IoT system with MQTT ingestion, AI decision engine, and hardware control"
)

@app.on_event("startup")
def startup():
    init_db()
    start_mqtt()

@app.get("/")
async def root():
    return {"status": "running", "system": "IoT Agent System"}

@app.get("/data")
async def get_data():
    return get_latest_data()

@app.get("/devices")
async def list_devices():
    return get_devices()

@app.get("/alerts")
async def list_alerts():
    return get_alerts()

@app.get("/health")
async def health():
    return {"status": "healthy"}
