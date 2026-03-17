// API services for yoga platform
import getAPIClient from './api'

const api = getAPIClient()

// ========== Auth Services ==========
export const authService = {
  register: (data: { email: string; password: string; full_name: string; age?: number }) =>
    api.post('/api/auth/register', data),

  login: (email: string, password: string) =>
    api.post('/api/auth/login', { email, password }),

  refreshToken: (refreshToken: string) =>
    api.post('/api/auth/refresh', { refresh_token: refreshToken }),

  changePassword: (oldPassword: string, newPassword: string) =>
    api.post('/api/auth/change-password', {
      old_password: oldPassword,
      new_password: newPassword,
    }),

  getProfile: () => api.get('/api/auth/me'),
}

// ========== Yoga Services ==========
export const yogaService = {
  getPoses: (difficulty?: string, limit?: number) =>
    api.get('/api/yoga/poses', {
      params: { difficulty, limit },
    }),

  getPose: (poseId: string) =>
    api.get(`/api/yoga/poses/${poseId}`),

  searchPoses: (query: string, limit?: number) =>
    api.get('/api/yoga/poses/search', {
      params: { q: query, limit },
    }),

  getPrograms: (category?: string, limit?: number) =>
    api.get('/api/yoga/programs', {
      params: { category, limit },
    }),

  getProgram: (programId: string) =>
    api.get(`/api/yoga/programs/${programId}`),

  generateYogaPlan: (data: {
    age: number
    fitness_goal: string
    experience_level: string
    injuries: string[]
    duration_weeks?: number
    sessions_per_week?: number
  }) =>
    api.post('/api/yoga/generate-plan', data),

  searchKnowledge: (query: string, topK?: number) =>
    api.get('/api/yoga/knowledge/search', {
      params: { q: query, top_k: topK },
    }),

  getPosesForGoal: (goal: string, difficulty?: string, limit?: number) =>
    api.get('/api/yoga/knowledge/poses-for-goal', {
      params: { goal, difficulty, limit },
    }),
}

// ========== Booking Services ==========
export const bookingService = {
  getMyBookings: () => api.get('/api/bookings/my-bookings'),

  getBooking: (bookingId: string) => api.get(`/api/bookings/id/${bookingId}`),

  createBooking: (data: {
    instructor_id: string
    class_type: string
    scheduled_time: string
    duration_minutes?: number
    notes?: string
  }) =>
    api.post('/api/bookings/create', data),

  updateBooking: (bookingId: string, data: Record<string, unknown>) =>
    api.put(`/api/bookings/id/${bookingId}`, data),

  cancelBooking: (bookingId: string, reason: string) =>
    api.post(`/api/bookings/id/${bookingId}/cancel`, { reason }),

  getInstructors: (limit?: number) =>
    api.get('/api/bookings/instructors/list', {
      params: { limit },
    }),

  getInstructor: (instructorId: string) =>
    api.get(`/api/bookings/instructors/${instructorId}`),

  getAvailableSlots: (instructorId: string, date: string) =>
    api.get(`/api/bookings/instructors/${instructorId}/available-slots`, {
      params: { date },
    }),

  getInstructorsBySpecialization: (specialization: string, limit?: number) =>
    api.get(`/api/bookings/instructors/by-specialization/${specialization}`, {
      params: { limit },
    }),
}

// ========== AI Services ==========
export const aiService = {
  chat: (message: string, context?: Record<string, unknown>) =>
    api.post('/api/ai/chat', {
      message,
      context,
    }),

  healthCheck: () => api.get('/api/ai/health'),
}

// ========== Admin Services ==========
export const adminService = {
  getAnalytics: () => api.get('/api/admin/analytics'),
  getPrograms: (limit?: number) => api.get('/api/admin/programs', { params: { limit } }),
  createProgram: (data: Record<string, unknown>) => api.post('/api/admin/programs', data),
  updateProgram: (programId: string, data: Record<string, unknown>) =>
    api.put(`/api/admin/programs/${programId}`, data),
  getInstructors: (limit?: number) => api.get('/api/admin/instructors', { params: { limit } }),
  createInstructor: (data: Record<string, unknown>) => api.post('/api/admin/instructors', data),
  updateInstructor: (instructorId: string, data: Record<string, unknown>) =>
    api.put(`/api/admin/instructors/${instructorId}`, data),
  getBookings: (limit?: number) => api.get('/api/admin/bookings', { params: { limit } }),
}
