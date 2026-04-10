# MCP Tools

## IoT Core Tools

### publish_mqtt
```json
{
  "topic": "sensors/device_001",
  "payload": {"temperature": 25.5, "humidity": 60}
}
```

### subscribe_mqtt
```json
{
  "topic": "sensors/#",
  "callback": "process_sensor_data"
}
```

## Cloud Integration Tools

### aws_publish_iot
```json
{
  "thing_name": "esp32_01",
  "shadow": {"state": {"desired": {"motor": "on"}}}
}
```

### azure_send_d2c
```json
{
  "device_id": "esp32_01",
  "message": {"temperature": 25.5}
}
```

### gcp_publish_telemetry
```json
{
  "device_id": "esp32_01",
  "telemetry": {"temperature": 25.5, "humidity": 60}
}
```

## Hardware Control Tools

### picoclaw_execute
```json
{
  "command": "motor_forward",
  "speed": 100,
  "duration_ms": 1000
}
```

### picoclaw_status
```json
{}
```

## Notification Tools

### telegram_send
```json
{
  "message": "Temperature alert: 32°C on device esp32_01"
}
```

### telegram_get_updates
```json
{}
```
