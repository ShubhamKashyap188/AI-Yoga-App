// API client configuration
import axios, { AxiosInstance } from 'axios'

let apiClient: AxiosInstance | null = null

const getAPIClient = (): AxiosInstance => {
  if (apiClient) {
    return apiClient
  }

  const baseURL = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000'

  apiClient = axios.create({
    baseURL,
    headers: {
      'Content-Type': 'application/json',
    },
  })

  // Add JWT token to requests if available
  apiClient.interceptors.request.use((config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  })

  // Handle response errors
  apiClient.interceptors.response.use(
    (response) => response,
    (error) => {
      if (error.response?.status === 401) {
        // Clear token and redirect to login
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        window.location.href = '/auth/login'
      }
      return Promise.reject(error)
    }
  )

  return apiClient
}

export default getAPIClient
