from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class SensorReading(BaseModel):
    device_id: str
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    timestamp: Optional[str] = None

class SensorData(BaseModel):
    id: int
    device_id: str
    temperature: Optional[float]
    humidity: Optional[float]
    timestamp: str

class Alert(BaseModel):
    id: int
    device_id: str
    alert_type: str
    message: Optional[str]
    timestamp: str

class DeviceCommand(BaseModel):
    device_id: str
    command: str

class AIDecision(BaseModel):
    action: str
    command: Optional[str] = None
    reasoning: Optional[str] = None
