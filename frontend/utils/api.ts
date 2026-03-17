// API client configuration
import axios, { AxiosInstance } from 'axios'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

interface APIConfig {
  baseURL: string
  headers?: Record<string, string>
}

let apiClient: AxiosInstance

export const initializeAPIClient = (config?: APIConfig) => {
  const defaultConfig: APIConfig = {
    baseURL: API_BASE_URL,
    headers: {
      'Content-Type': 'application/json',
    },
  }

  const finalConfig = { ...defaultConfig, ...config }

  apiClient = axios.create(finalConfig)

  // Add token to requests
  apiClient.interceptors.request.use((config) => {
    const token = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  })

  // Handle errors
  apiClient.interceptors.response.use(
    (response) => response,
    (error) => {
      if (error.response?.status === 401) {
        // Handle unauthorized
        localStorage.removeItem('access_token')
        window.location.href = '/auth/login'
      }
      return Promise.reject(error)
    }
  )

  return apiClient
}

export const getAPIClient = (): AxiosInstance => {
  if (!apiClient) {
    initializeAPIClient()
  }
  return apiClient
}

export default getAPIClient
