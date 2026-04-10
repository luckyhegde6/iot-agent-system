import React from 'react'

function DeviceList({ devices, data }) {
  return (
    <div className="card">
      <h2 className="card-title">Devices</h2>
      {devices.length === 0 ? (
        <div className="no-data">No devices connected</div>
      ) : (
        <div className="device-list">
          {devices.map((device) => (
            <div key={device} className="device-item">
              <span className="device-name">{device}</span>
              <span className="device-status">
                {data[device]?.temp ? `${data[device].temp}°C` : 'N/A'}
              </span>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default DeviceList
