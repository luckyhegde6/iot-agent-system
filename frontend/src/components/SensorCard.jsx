import React from 'react'

function SensorCard({ data }) {
  const devices = Object.values(data)
  const latestDevice = devices[devices.length - 1] || {}

  const avgTemp = devices.length > 0
    ? (devices.reduce((sum, d) => sum + (d.temp || 0), 0) / devices.length).toFixed(1)
    : '--'
  const avgHumidity = devices.length > 0
    ? (devices.reduce((sum, d) => sum + (d.humidity || 0), 0) / devices.length).toFixed(1)
    : '--'

  return (
    <div className="card">
      <h2 className="card-title">Current Readings</h2>
      <div className="readings-grid">
        <div>
          <div className="reading-value">
            {avgTemp}
            <span className="reading-unit">°C</span>
          </div>
          <div style={{ color: '#64748b', fontSize: '0.875rem' }}>Temperature</div>
        </div>
        <div>
          <div className="reading-value">
            {avgHumidity}
            <span className="reading-unit">%</span>
          </div>
          <div style={{ color: '#64748b', fontSize: '0.875rem' }}>Humidity</div>
        </div>
      </div>
    </div>
  )
}

export default SensorCard
