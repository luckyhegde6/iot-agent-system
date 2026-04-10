from datetime import datetime
from app.db import insert_reading, insert_alert

TEMP_THRESHOLD_HIGH = 30.0
TEMP_THRESHOLD_LOW = 10.0
HUMIDITY_THRESHOLD_HIGH = 80.0

def process_sensor_data(device_id: str, payload: dict) -> dict:
    temperature = payload.get("temperature")
    humidity = payload.get("humidity")
    timestamp = payload.get("timestamp", datetime.utcnow().isoformat())
    
    insert_reading(device_id, temperature, humidity, timestamp)
    
    processed = {
        "device_id": device_id,
        "temperature": temperature,
        "humidity": humidity,
        "timestamp": timestamp,
        "anomalies": []
    }
    
    if temperature is not None:
        if temperature > TEMP_THRESHOLD_HIGH:
            processed["anomalies"].append("high_temperature")
            insert_alert(device_id, "high_temperature", f"Temperature {temperature}C exceeds threshold")
        elif temperature < TEMP_THRESHOLD_LOW:
            processed["anomalies"].append("low_temperature")
            insert_alert(device_id, "low_temperature", f"Temperature {temperature}C below threshold")
    
    if humidity is not None and humidity > HUMIDITY_THRESHOLD_HIGH:
        processed["anomalies"].append("high_humidity")
        insert_alert(device_id, "high_humidity", f"Humidity {humidity}% exceeds threshold")
    
    return processed
