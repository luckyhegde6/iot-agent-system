import asyncio
import json
import serial
from typing import Dict, List, Optional
from dataclasses import dataclass

PICO_CLAW_SERIAL = "/dev/serial0"
BAUD_RATE = 115200

@dataclass
class Rule:
    name: str
    condition: callable
    action: str
    command: str
    priority: int = 0

class DecisionEngine:
    def __init__(self):
        self.rules = self._load_rules()
        self.history = []
    
    def _load_rules(self) -> List[Rule]:
        return [
            Rule(
                name="HIGH_TEMP",
                condition=lambda d: d.get("temperature", 0) > 30,
                action="cooling",
                command="motor_on",
                priority=1
            ),
            Rule(
                name="LOW_TEMP",
                condition=lambda d: d.get("temperature", 0) < 10,
                action="heating",
                command="heater_on",
                priority=1
            ),
            Rule(
                name="HIGH_HUMIDITY",
                condition=lambda d: d.get("humidity", 0) > 80,
                action="dehumidify",
                command="fan_on",
                priority=2
            ),
        ]
    
    def evaluate(self, data: Dict) -> Dict:
        triggered_rules = []
        
        for rule in sorted(self.rules, key=lambda r: r.priority):
            if rule.condition(data):
                triggered_rules.append(rule)
        
        if not triggered_rules:
            return {"action": "none", "rules_matched": []}
        
        primary_rule = triggered_rules[0]
        return {
            "action": primary_rule.action,
            "command": primary_rule.command,
            "rules_matched": [r.name for r in triggered_rules],
            "reasoning": f"{primary_rule.name} triggered: {primary_rule.action}"
        }
    
    def log_decision(self, data: Dict, decision: Dict):
        self.history.append({
            "data": data,
            "decision": decision,
            "timestamp": asyncio.get_event_loop().time()
        })

engine = DecisionEngine()

async def send_telegram_message(message: str, bot_token: str, chat_id: str) -> bool:
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {"chat_id": chat_id, "text": message}
    try:
        import aiohttp
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=payload) as resp:
                return resp.status == 200
    except Exception as e:
        print(f"Telegram error: {e}")
        return False

def execute_picoclaw_command(command: str) -> bool:
    try:
        ser = serial.Serial(PICO_CLAW_SERIAL, BAUD_RATE, timeout=1)
        ser.write(f"{command}\n".encode())
        response = ser.readline().decode().strip()
        ser.close()
        print(f"PicoClaw response: {response}")
        return True
    except serial.SerialException as e:
        print(f"PicoClaw connection error: {e}")
        return False
    except Exception as e:
        print(f"PicoClaw error: {e}")
        return False

def analyze_and_decide(data: Dict) -> Dict:
    return engine.evaluate(data)

def execute_action(decision: Dict) -> bool:
    if decision.get("action") == "none":
        return False
    
    command = decision.get("command")
    if not command:
        return False
    
    success = execute_picoclaw_command(command)
    if success:
        engine.log_decision({}, decision)
    
    return success

async def analyze_and_notify(data: Dict, bot_token: str = None, chat_id: str = None) -> Dict:
    decision = analyze_and_decide(data)
    engine.log_decision(data, decision)
    
    if decision.get("action") != "none" and bot_token and chat_id:
        message = (
            f"Alert: {decision['action'].upper()}\n"
            f"Device: {data.get('device_id', 'unknown')}\n"
            f"Temp: {data.get('temperature', 'N/A')}C\n"
            f"Humidity: {data.get('humidity', 'N/A')}%\n"
            f"Action: {decision.get('command')}"
        )
        await send_telegram_message(message, bot_token, chat_id)
    
    return decision

def get_decision_history(limit: int = 50) -> List[Dict]:
    return engine.history[-limit:]
