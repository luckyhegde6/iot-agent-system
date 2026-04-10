import json
import paho.mqtt.client as mqtt
from datetime import datetime

MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "sensors/+/data"
COMMAND_TOPIC_PREFIX = "commands/"

latest_data = {}
alerts_store = {}

client = None

def on_connect(mqtt_client, userdata, flags, rc):
    print(f"MQTT Connected with result code {rc}")
    mqtt_client.subscribe(MQTT_TOPIC)
    print(f"Subscribed to {MQTT_TOPIC}")

def on_message(mqtt_client, userdata, msg):
    global latest_data, alerts_store
    try:
        topic_parts = msg.topic.split("/")
        device_id = topic_parts[1]
        
        payload = json.loads(msg.payload.decode())
        payload["device_id"] = device_id
        payload["received_at"] = datetime.utcnow().isoformat()
        
        latest_data[device_id] = payload
        alerts_store[device_id] = analyze_sensor_data(payload)
        
        print(f"📥 {device_id} → temp: {payload.get('temperature')}°C, humidity: {payload.get('humidity')}%")
        
        if alerts_store[device_id]:
            for alert in alerts_store[device_id]:
                print(f"  ⚠️ {alert}")
                trigger_action(device_id, alert)
                
    except Exception as e:
        print(f"Error processing message: {e}")

def analyze_sensor_data(data):
    alerts = []
    temp = data.get("temperature", 0)
    humidity = data.get("humidity", 0)
    
    if temp > 30:
        alerts.append("HIGH_TEMP")
    if temp < 10:
        alerts.append("LOW_TEMP")
    if humidity > 80:
        alerts.append("HIGH_HUMIDITY")
    
    return alerts

def trigger_action(device_id, alert_type):
    command = None
    if alert_type == "HIGH_TEMP":
        command = "motor_on"
    elif alert_type == "LOW_TEMP":
        command = "heater_on"
    elif alert_type == "HIGH_HUMIDITY":
        command = "fan_on"
    
    if command:
        command_topic = f"{COMMAND_TOPIC_PREFIX}{device_id}"
        client.publish(command_topic, command)
        print(f"  ⚙️ Published command to {command_topic}: {command}")

def start_mqtt():
    global client
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.loop_start()
    print("MQTT client started")

def get_latest_data():
    return latest_data

def get_alerts():
    return alerts_store

def get_devices():
    return list(latest_data.keys())
