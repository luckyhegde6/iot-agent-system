import React, { useState, useEffect } from 'react'
import DeviceList from './components/DeviceList'
import SensorCard from './components/SensorCard'
import AlertsPanel from './components/AlertsPanel'
import SensorChart from './components/SensorChart'
import { fetchIoTData, fetchDevices, fetchAlerts } from './services/api'

function App() {
  const [data, setData] = useState({})
  const [devices, setDevices] = useState([])
  const [alerts, setAlerts] = useState({})
  const [isOnline, setIsOnline] = useState(true)

  const pollInterval = 3000

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [dataRes, devicesRes, alertsRes] = await Promise.all([
          fetchIoTData(),
          fetchDevices(),
          fetchAlerts()
        ])
        setData(dataRes)
        setDevices(devicesRes)
        setAlerts(alertsRes)
        setIsOnline(true)
      } catch (error) {
        console.error('Failed to fetch IoT data:', error)
        setIsOnline(false)
      }
    }

    fetchData()
    const interval = setInterval(fetchData, pollInterval)
    return () => clearInterval(interval)
  }, [])

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <h1 className="dashboard-title">IoT Agent Dashboard</h1>
        <div className="status-badge">
          <span className={`status-dot ${!isOnline ? 'offline' : ''}`}></span>
          <span>{isOnline ? 'Live' : 'Offline'}</span>
        </div>
      </header>

      <div className="dashboard-grid">
        <DeviceList devices={Object.keys(data)} data={data} />
        <SensorCard data={data} />
        <AlertsPanel alerts={alerts} />
      </div>

      <div className="dashboard-grid">
        <SensorChart data={data} />
      </div>
    </div>
  )
}

export default App
