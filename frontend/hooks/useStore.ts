// Zustand store for global app state
import { create } from 'zustand'

interface User {
  id: string
  email: string
  full_name: string
  age?: number
  fitness_level?: string
  fitness_goal?: string
}

interface AppState {
  // Auth state
  isAuthenticated: boolean
  user: User | null
  loading: boolean

  // Actions
  setUser: (user: User | null) => void
  setAuthenticated: (authenticated: boolean) => void
  setLoading: (loading: boolean) => void
  logout: () => void
}

export const useStore = create<AppState>((set) => ({
  isAuthenticated: false,
  user: null,
  loading: false,

  setUser: (user) => set({ user }),
  setAuthenticated: (authenticated) => set({ isAuthenticated: authenticated }),
  setLoading: (loading) => set({ loading }),
  logout: () => set({ isAuthenticated: false, user: null }),
}))
