import axios from 'axios'

const API_BASE = 'http://192.168.0.7:8000'

export const fetchIoTData = async () => {
  const response = await axios.get(`${API_BASE}/data`)
  return response.data
}

export const fetchDevices = async () => {
  const response = await axios.get(`${API_BASE}/devices`)
  return response.data
}

export const fetchAlerts = async () => {
  const response = await axios.get(`${API_BASE}/alerts`)
  return response.data
}
