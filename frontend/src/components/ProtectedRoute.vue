<template>
  <div v-if="isLoading" class="loading">
    <p>Загрузка...</p>
  </div>
  <div v-else-if="!isAuthenticated" class="unauthorized">
    <h2>Доступ запрещен</h2>
    <p>Для доступа к этой странице необходимо войти в систему.</p>
    <router-link to="/login" class="btn btn-primary">Войти</router-link>
  </div>
  <div v-else-if="requiresAdmin && !isAdmin" class="forbidden">
    <h2>Недостаточно прав</h2>
    <p>Для доступа к этой странице требуются права администратора.</p>
    <router-link to="/" class="btn btn-secondary">На главную</router-link>
  </div>
  <slot v-else />
</template>

<script>
import { useAuth } from '../composables/useAuth'
import { onMounted } from 'vue'

export default {
  name: 'ProtectedRoute',
  props: {
    requiresAdmin: {
      type: Boolean,
      default: false
    }
  },
  setup(props) {
    const { isAuthenticated, isAdmin, isLoading, checkAuth } = useAuth()

    onMounted(async () => {
      await checkAuth()
    })

    return {
      isAuthenticated,
      isAdmin,
      isLoading,
      requiresAdmin: props.requiresAdmin
    }
  }
}
</script>

<style scoped>
.loading, .unauthorized, .forbidden {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 200px;
  text-align: center;
  padding: 2rem;
}

.loading p {
  font-size: 1.2rem;
  color: #666;
}

.unauthorized h2, .forbidden h2 {
  color: #e74c3c;
  margin-bottom: 1rem;
}

.unauthorized p, .forbidden p {
  color: #666;
  margin-bottom: 1.5rem;
  max-width: 400px;
}

.btn {
  display: inline-block;
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 4px;
  text-decoration: none;
  font-weight: 500;
  cursor: pointer;
  transition: background-color 0.2s;
}

.btn-primary {
  background-color: #3498db;
  color: white;
}

.btn-primary:hover {
  background-color: #2980b9;
}

.btn-secondary {
  background-color: #95a5a6;
  color: white;
}

.btn-secondary:hover {
  background-color: #7f8c8d;
}
</style>
