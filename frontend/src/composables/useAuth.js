import { ref, computed } from 'vue'
import axios from 'axios'

// API базовый URL
const API_BASE_URL = 'http://127.0.0.1:8000'

// Создаем axios instance с базовой конфигурацией
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Состояние авторизации
const user = ref(null)
const token = ref(localStorage.getItem('token'))
const isLoading = ref(false)
const error = ref(null)

// Устанавливаем токен в заголовки если он есть
if (token.value) {
  api.defaults.headers.common['Authorization'] = `Bearer ${token.value}`
}

// Computed свойства
const isAuthenticated = computed(() => !!token.value && !!user.value)
const isAdmin = computed(() => user.value?.role_level === 2)
const isUser = computed(() => user.value?.role_level >= 1)

// Функции для работы с токеном
const setToken = (newToken) => {
  token.value = newToken
  if (newToken) {
    localStorage.setItem('token', newToken)
    api.defaults.headers.common['Authorization'] = `Bearer ${newToken}`
  } else {
    localStorage.removeItem('token')
    delete api.defaults.headers.common['Authorization']
  }
}

const clearAuth = () => {
  user.value = null
  setToken(null)
  error.value = null
}

// Функции API
const login = async (username, password) => {
  isLoading.value = true
  error.value = null
  
  try {
    const formData = new FormData()
    formData.append('username', username)
    formData.append('password', password)
    
    const response = await api.post('/auth/token', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
    })
    
    const { access_token, user: userData } = response.data
    setToken(access_token)
    user.value = userData
    
    return { success: true, user: userData }
  } catch (err) {
    error.value = err.response?.data?.detail || 'Ошибка входа'
    return { success: false, error: error.value }
  } finally {
    isLoading.value = false
  }
}

const register = async (userData) => {
  isLoading.value = true
  error.value = null
  
  try {
    const response = await api.post('/auth/register', userData)
    return { success: true, user: response.data }
  } catch (err) {
    error.value = err.response?.data?.detail || 'Ошибка регистрации'
    return { success: false, error: error.value }
  } finally {
    isLoading.value = false
  }
}

const logout = () => {
  clearAuth()
}

const fetchUser = async () => {
  if (!token.value) return false
  
  try {
    const response = await api.get('/auth/me')
    user.value = response.data
    return true
  } catch (err) {
    // Если токен недействителен, очищаем авторизацию
    if (err.response?.status === 401) {
      clearAuth()
    }
    return false
  }
}

const checkAuth = async () => {
  if (token.value && !user.value) {
    return await fetchUser()
  }
  return isAuthenticated.value
}

// Проверяем авторизацию при загрузке
if (token.value) {
  fetchUser()
}

// Interceptor для обработки ошибок авторизации
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      clearAuth()
    }
    return Promise.reject(error)
  }
)

export function useAuth() {
  return {
    // Состояние
    user: computed(() => user.value),
    token: computed(() => token.value),
    isLoading: computed(() => isLoading.value),
    error: computed(() => error.value),
    
    // Computed
    isAuthenticated,
    isAdmin,
    isUser,
    
    // Методы
    login,
    register,
    logout,
    fetchUser,
    checkAuth,
    clearError: () => { error.value = null },
    
    // API instance для прямых запросов
    api,
  }
}
