import React from 'react'

const ALERT_ICONS = {
  HIGH_TEMP: '🔥',
  LOW_TEMP: '❄️',
  HIGH_HUMIDITY: '💧'
}

const ALERT_COLORS = {
  HIGH_TEMP: '#ef4444',
  LOW_TEMP: '#3b82f6',
  HIGH_HUMIDITY: '#f59e0b'
}

function AlertsPanel({ alerts }) {
  const allAlerts = Object.entries(alerts).flatMap(([device, deviceAlerts]) =>
    deviceAlerts.map((alert) => ({ device, alert }))
  )

  return (
    <div className="card">
      <h2 className="card-title">Alerts</h2>
      {allAlerts.length === 0 ? (
        <div className="no-data">No active alerts</div>
      ) : (
        allAlerts.map((item, index) => (
          <div key={index} className="alert-item">
            <span className="alert-icon">{ALERT_ICONS[item.alert] || '⚠️'}</span>
            <div className="alert-text">
              <strong>{item.device}</strong>: {item.alert.replace('_', ' ')}
            </div>
          </div>
        ))
      )}
    </div>
  )
}

export default AlertsPanel
