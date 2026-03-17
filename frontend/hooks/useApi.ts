// Custom hook for API calls
import { useState, useCallback } from 'react'

interface UseApiOptions {
  onSuccess?: (data: any) => void
  onError?: (error: any) => void
}

export const useApi = (apiFunction: (...args: any[]) => Promise<any>, options?: UseApiOptions) => {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<any>(null)
  const [data, setData] = useState<any>(null)

  const execute = useCallback(
    async (...args: any[]) => {
      try {
        setLoading(true)
        setError(null)
        const response = await apiFunction(...args)
        const result = response.data
        setData(result)
        options?.onSuccess?.(result)
        return result
      } catch (err) {
        setError(err)
        options?.onError?.(err)
        throw err
      } finally {
        setLoading(false)
      }
    },
    [apiFunction, options]
  )

  return { execute, loading, error, data }
}
