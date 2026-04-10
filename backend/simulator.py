#!/usr/bin/env python3
"""
Mock MQTT sensor data simulator.
Run this instead of ESP hardware for local development.
"""
import json
import random
import time
import paho.mqtt.client as mqtt

MQTT_BROKER = "localhost"
MQTT_PORT = 1883
DEVICES = ["esp32_1", "esp8266_1", "esp32_2"]

def generate_reading(device_id: str) -> dict:
    base_temp = 22 if "esp32" in device_id else 24
    base_humidity = 55 if "esp32" in device_id else 60
    
    return {
        "device_id": device_id,
        "temperature": round(base_temp + random.uniform(-5, 10), 1),
        "humidity": round(base_humidity + random.uniform(-10, 30), 1)
    }

def simulate_anomalies(device_id: str) -> dict:
    reading = generate_reading(device_id)
    
    if random.random() < 0.1:
        reading["temperature"] = round(30 + random.uniform(1, 5), 1)
    elif random.random() < 0.05:
        reading["temperature"] = round(5 + random.uniform(-3, 2), 1)
    elif random.random() < 0.08:
        reading["humidity"] = round(80 + random.uniform(1, 15), 1)
    
    return reading

def main():
    client = mqtt.Client()
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    print("Mock MQTT simulator started")
    print(f"Publishing to devices: {DEVICES}")
    print("Press Ctrl+C to stop\n")

    interval = 5

    try:
        while True:
            for device in DEVICES:
                reading = simulate_anomalies(device)
                topic = f"sensors/{device}/data"
                payload = json.dumps(reading)
                
                client.publish(topic, payload)
                print(f"📤 {topic}: temp={reading['temperature']}°C, humidity={reading['humidity']}%")
            
            print(f"--- Next reading in {interval}s ---\n")
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nSimulator stopped")
        client.disconnect()

if __name__ == "__main__":
    main()
