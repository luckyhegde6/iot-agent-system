# AI Agent Orchestration

## Agent Roles

### 1. Data Ingestion Agent
- Subscribes to MQTT topics
- Validates sensor payloads
- Routes to processing pipeline

### 2. Analytics Agent
- Performs anomaly detection
- Calculates threshold violations
- Triggers alerts

### 3. Decision Agent
- Evaluates sensor conditions
- Selects appropriate actions
- Logs decisions for audit

### 4. Action Agent
- Executes PicoClaw commands
- Coordinates multi-cloud updates
- Handles failure recovery

### 5. Notification Agent
- Sends Telegram alerts
- Formats messages per user preference
- Rate limits notifications

## Decision Flow

```
Sensor Data → Ingestion → Analytics → Decision → Action → Notify
                ↓           ↓           ↓          ↓
            Validate    Anomaly     Select    Execute
                        Detect      Action    Command
```

## Multi-Cloud Sync Strategy

1. **Local First**: Execute on Raspberry Pi immediately
2. **Cloud Mirror**: Update AWS IoT / Azure IoT / GCP shadows
3. **Conflict Resolution**: Last-write-wins with timestamp
4. **Fallback**: Retry failed cloud updates with exponential backoff
