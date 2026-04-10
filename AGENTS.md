# IoT Agent System

Distributed IoT system: ESP sensors → Raspberry Pi Zero W → AI-driven actions → PicoClaw + Telegram.

## Stack

- Python 3.11+ with FastAPI
- ESP32/ESP8266 + DHT22 sensors
- MQTT (Mosquitto) broker on Raspberry Pi
- SQLite for persistence
- Sipeed PicoClaw for motor control
- Telegram Bot (@Pico418rpi_bot) for alerts
- Multi-cloud sync: AWS IoT Core, Azure IoT Hub, GCP Cloud IoT

## Architecture

```
ESP32/ESP8266 → MQTT (sensors/{device_id}/data) → FastAPI → AI Agent → PicoClaw
                                                       ↓
                                                  Telegram Bot
                                                       ↓
                                         Multi-Cloud MCP Sync
```

## Weekend Phases

### Weekend 1: Data Pipeline
```bash
cd backend && pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0
```

### Weekend 2: React Dashboard
```bash
cd frontend && npm install && npm run dev
```

### Weekend 3: AI Decision Engine
Decision engine in `app/services/agent.py` with rule-based evaluation.

## Key Files

| File | Purpose |
|------|---------|
| `app/mqtt_client.py` | MQTT subscriber on `sensors/+/data`, in-memory state, alerts |
| `app/services/agent.py` | DecisionEngine with rule-based evaluation + PicoClaw/Telegram |
| `app/telegram_bot.py` | Telegram bot handlers (`/status`, `/data`, `/alerts`) |
| `.ai/mcp_config.json` | Multi-cloud MCP server configuration |

## Decision Rules

| Condition | Action | Command |
|-----------|--------|---------|
| temp > 30°C | cooling | `motor_on` |
| temp < 10°C | heating | `heater_on` |
| humidity > 80% | dehumidify | `fan_on` |

## Raspberry Pi Configuration

- **Pi IP**: `192.168.0.7`
- **PicoClaw Serial**: `/dev/serial0`
- **MQTT Broker**: `localhost:1883`
- **API Server**: `0.0.0.0:8000`
- **Telegram Bot**: @Pico418rpi_bot

## ESP Configuration

- `mqtt_server` = `192.168.0.7` (already configured in `.ino` files)
- Topics: `sensors/{device_id}/data` (e.g., `sensors/esp32_1/data`)
- DHT22 on GPIO 4 (ESP32) or GPIO 2 (ESP8266)

## Docker

```bash
cd infra && docker-compose up -d
```

## Testing

```bash
pytest tests/test_processor.py -v
```
