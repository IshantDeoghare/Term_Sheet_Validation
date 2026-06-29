import axios, { type AxiosProgressEvent } from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api',
  timeout: 20000,
})

api.interceptors.request.use((config) => {
  const token = window.localStorage.getItem('access_token')
  if (token) {
    if (!config.headers) {
      config.headers = {} as unknown as typeof config.headers
    }
    ;(config.headers as Record<string, string>).Authorization = `Bearer ${token}`
  }
  return config
})

export const login = (email: string, password: string) => {
  const params = new URLSearchParams()
  params.set('username', email)
  params.set('password', password)
  return api.post('/auth/login', params.toString(), {
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  })
}

export const logout = () => {
  window.localStorage.removeItem('access_token')
}

export const setAuthToken = (token: string) => {
  window.localStorage.setItem('access_token', token)
}

export const uploadDocument = (
  formData: FormData,
  onUploadProgress?: (progressEvent: AxiosProgressEvent) => void,
) =>
  api.post('/documents/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
    onUploadProgress,
  })

export const getValidationResult = (documentId: number) =>
  api.get(`/validations/${documentId}`)

export const getValidationHistory = () => api.get('/validations/history')

export default api
