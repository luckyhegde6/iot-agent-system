import React, { useEffect, useRef } from 'react'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler
} from 'chart.js'
import { Line } from 'react-chartjs-2'

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler
)

function SensorChart({ data }) {
  const chartRef = useRef(null)

  const devices = Object.keys(data)
  const labels = devices.length > 0 ? [devices[devices.length - 1]] : []
  const tempData = devices.length > 0 ? [data[devices[devices.length - 1]]?.temp || 0] : []
  const humidityData = devices.length > 0 ? [data[devices[devices.length - 1]]?.humidity || 0] : []

  const chartData = {
    labels,
    datasets: [
      {
        label: 'Temperature (°C)',
        data: tempData,
        borderColor: '#ef4444',
        backgroundColor: 'rgba(239, 68, 68, 0.1)',
        fill: true,
        tension: 0.4
      },
      {
        label: 'Humidity (%)',
        data: humidityData,
        borderColor: '#3b82f6',
        backgroundColor: 'rgba(59, 130, 246, 0.1)',
        fill: true,
        tension: 0.4
      }
    ]
  }

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
        labels: {
          color: '#94a3b8'
        }
      }
    },
    scales: {
      x: {
        grid: {
          color: '#334155'
        },
        ticks: {
          color: '#94a3b8'
        }
      },
      y: {
        grid: {
          color: '#334155'
        },
        ticks: {
          color: '#94a3b8'
        }
      }
    }
  }

  return (
    <div className="card">
      <h2 className="card-title">Sensor Trends</h2>
      <div className="chart-container">
        <Line ref={chartRef} data={chartData} options={options} />
      </div>
    </div>
  )
}

export default SensorChart
