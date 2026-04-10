# IoT Agent System

**Raspberry Pi Zero W + ESP32 + AI Agent + PicoClaw**

A distributed IoT system: ESP32 → MQTT → Raspberry Pi (192.168.0.7) → FastAPI → AI → PicoClaw + Telegram (@Pico418rpi_bot).

---

## Complete Setup Guide

### Hardware Configuration

| Component | Connection | Details |
|-----------|------------|---------|
| Raspberry Pi Zero W | Network | `192.168.0.8` |
| PicoClaw | USB/Serial | `/dev/serial0` on Pi |
| ESP32 | WiFi + MQTT | Publishes to Pi broker |
| DHT22 | GPIO 4 | Temperature/Humidity sensor |

---

## Step 1: Raspberry Pi Setup

### Flash Raspberry Pi OS

1. Download [Raspberry Pi Imager](https://www.raspberrypi.com/software/)
2. Select "Raspberry Pi OS Lite" (headless) or "Raspberry Pi OS with desktop"
3. Configure:
   - Hostname: `raspberrypi`
   - Enable SSH
   - Set WiFi credentials
   - Set username/password

### Initial SSH Connection

```bash
ssh lucky@192.168.0.8
```
---

## Step 2: Install MQTT Broker (Mosquitto)

```bash
# On Raspberry Pi
sudo apt update
sudo apt install -y mosquitto mosquitto-clients

# Enable and start
sudo systemctl enable mosquitto
sudo systemctl start mosquitto

# Verify it's running
sudo systemctl status mosquitto
```

### Configure Mosquitto (Optional)

```bash
sudo nano /etc/mosquitto/mosquitto.conf
```

Add:
```
listener 1883
allow_anonymous true
```

Restart:
```bash
sudo systemctl restart mosquitto
```

### Test MQTT Locally

```bash
# Terminal 1 - Subscribe
mosquitto_sub -t sensors/# -v

# Terminal 2 - Publish test
mosquitto_pub -t sensors/test -m '{"test":"hello"}'
```

---

## Step 3: Install Python Backend

```bash
# On Raspberry Pi
sudo apt install -y python3 python3-pip git

# Clone/copy project
cd ~
git clone <your-repo-url> iot-agent
cd iot-agent/backend

# Install dependencies
pip3 install -r requirements.txt
```

### Create Environment File

```bash
nano ~/iot-agent/backend/.env
```

```
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here
MQTT_BROKER=localhost
MQTT_PORT=1883
PICO_CLAW_SERIAL=/dev/serial0
```

### Get Your Telegram Credentials

1. Open Telegram, chat with `@BotFather`
2. Send `/newbot` and follow instructions
3. Copy the bot token
4. Start your bot, then get your chat ID from `@userinfobot`

### Run Backend

```bash
cd ~/iot-agent/backend
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Test Backend API

```bash
# From any machine on network
curl http://192.168.0.8:8000/
curl http://192.168.0.8:8000/health
```

### Run Backend on Boot (Optional)

```bash
# Create systemd service
sudo nano /etc/systemd/system/iot-backend.service
```

```
[Unit]
Description=IoT Agent Backend
After=network.target mosquitto.service

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/iot-agent/backend
ExecStart=/usr/bin/python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable iot-backend
sudo systemctl start iot-backend
```

---

## Step 4: ESP32 Setup

### Install Arduino IDE

1. Download from https://www.arduino.cc/en/software
2. Add ESP32 board support:
   - File → Preferences → Additional Boards Manager URLs:
   ```
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```
3. Tools → Board → ESP32 Arduino → "ESP32 Dev Module"

### Install Required Libraries

Sketch → Include Library → Manage Libraries:
- `PubSubClient` by Nick O'Leary
- `DHT sensor library` by Adafruit
- `Adafruit Unified Sensor`

### Configure ESP32 Sketch

Edit `esp/esp32_publisher.ino`:

```cpp
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* mqtt_server = "192.168.0.8";  // Your Pi IP
const char* DEVICE_ID = "esp32_1";
```

### Wire DHT22 Sensor

| DHT22 Pin | ESP32 |
|-----------|-------|
| VCC (1) | 3.3V |
| DATA (2) | GPIO 4 |
| NC (3) | - |
| GND (4) | GND |

> Add a 10K pull-up resistor between DATA and VCC

### Flash the Sketch

1. Connect ESP32 via USB
2. Tools → Port → COMX (or /dev/ttyUSB0)
3. Upload button (→)

### Verify ESP32 is Publishing

On Raspberry Pi:
```bash
mosquitto_sub -t sensors/esp32_1/data -v
```

You should see JSON data appearing every 10 seconds.

---

## Step 5: React Dashboard (Optional - Run on Your PC)

```bash
cd frontend
npm install
npm run dev
```

Edit `frontend/src/services/api.js`:
```javascript
const API_BASE = 'http://192.168.0.8:8000'
```

Open: `http://localhost:3000`

---

## Telegram Bot Commands

Start a chat with **@Pico418rpi_bot**:

| Command | Description |
|---------|-------------|
| `/start` | Activate bot |
| `/status` | System status |
| `/devices` | List connected devices |
| `/alerts` | Recent alerts |
| `/data` | Latest sensor readings |

---

## Architecture

```
┌──────────────┐     WiFi/MQTT      ┌─────────────────────────────────────┐
│              │ ──────────────────▶│         Raspberry Pi Zero W        │
│    ESP32     │                    │                                     │
│   + DHT22    │                    │  ┌────────────┐  ┌──────────────┐  │
│              │                    │  │  Mosquitto │  │   FastAPI    │  │
└──────────────┘                    │  │   Broker   │─▶│   Backend    │  │
                                   │  │  :1883     │  │   :8000      │  │
                                   │  └────────────┘  └──────┬───────┘  │
                                   │                        │           │
                                   │            ┌───────────┼───────────┐ │
                                   │            ▼           ▼           ▼ │
                                   │  ┌────────────┐ ┌───────────┐ ┌─────┐│
                                   │  │  SQLite    │ │  PicoClaw │ │Tgram ││
                                   │  │  Database  │ │  (serial) │ │ @Bot ││
                                   │  └────────────┘ └───────────┘ └─────┘│
                                   └─────────────────────────────────────┘
```

---

## Quick Reference

### Common Commands

```bash
# SSH to Pi
ssh pi@192.168.0.7

# Check backend logs
sudo journalctl -u iot-backend -f

# Check MQTT
mosquitto_pub -t sensors/test -m '{"test":"ok"}'
mosquitto_sub -t sensors/#

# Restart services
sudo systemctl restart mosquitto iot-backend
```

### ESP32 Payload Format

```json
{
  "device_id": "esp32_1",
  "temp": 28.5,
  "humidity": 65
}
```

### MQTT Topics

| Topic | Direction | Description |
|-------|-----------|-------------|
| `sensors/esp32_1/data` | ESP → Pi | Sensor readings |
| `commands/esp32_1` | Pi → ESP | Control commands |

### Decision Rules

| Condition | Action | PicoClaw Command |
|-----------|--------|-----------------|
| temp > 30°C | cooling | `motor_on` |
| temp < 10°C | heating | `heater_on` |
| humidity > 80% | dehumidify | `fan_on` |

---

## Troubleshooting

### ESP won't connect to WiFi
- Verify SSID/password
- Check if 2.4GHz (not 5GHz)

### ESP won't connect to MQTT
- Verify Pi IP address
- Check Mosquitto is running: `sudo systemctl status mosquitto`
- Test from ESP network: `mosquitto_pub -h 192.168.0.7 -t test -m ok`

### Backend won't start
- Check Python dependencies: `pip3 install -r requirements.txt`
- Verify port 8000 not in use: `sudo lsof -i :8000`

### PicoClaw not responding
- Check serial connection: `ls -l /dev/serial0`
- Verify permissions: `sudo usermod -a -G dialout pi`

---

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `http://192.168.0.7:8000/` | GET | Health check |
| `http://192.168.0.7:8000/data` | GET | Latest sensor data |
| `http://192.168.0.7:8000/devices` | GET | Connected devices |
| `http://192.168.0.7:8000/alerts` | GET | Active alerts |
| `http://192.168.0.7:8000/health` | GET | System health |
