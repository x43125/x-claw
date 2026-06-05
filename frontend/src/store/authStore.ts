import { create } from 'zustand'
import { persist } from 'zustand/middleware'

interface User {
  id: number
  username: string
  email: string
  role: string
}

interface AuthState {
  user: User | null
  token: string | null
  isAuthenticated: boolean
  isLoading: boolean
  
  // Actions
  setAuth: (user: User, token: string) => void
  logout: () => void
  checkAuth: () => void
  setLoading: (loading: boolean) => void
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set, get) => ({
      user: null,
      token: null,
      isAuthenticated: false,
      isLoading: false,

      setAuth: (user: User, token: string) => {
        set({ user, token, isAuthenticated: true })
        // 设置axios默认headers
        if (typeof window !== 'undefined') {
          localStorage.setItem('token', token)
        }
      },

      logout: () => {
        set({ user: null, token: null, isAuthenticated: false })
        if (typeof window !== 'undefined') {
          localStorage.removeItem('token')
        }
      },

      checkAuth: () => {
        const state = get()
        if (typeof window !== 'undefined') {
          const token = localStorage.getItem('token')
          const user = localStorage.getItem('user')
          
          if (token && user) {
            set({
              token,
              user: JSON.parse(user),
              isAuthenticated: true
            })
          }
        }
      },

      setLoading: (loading: boolean) => {
        set({ isLoading: loading })
      },
    }),
    {
      name: 'auth-storage',
    }
  )
)