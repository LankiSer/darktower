<template>
  <ProtectedRoute requires-admin>
    <div class="container admin-panel">
      <h1>Панель администратора</h1>
      
      <div class="admin-sections">
        <section class="users-section">
          <h2>Управление пользователями</h2>
          
          <div v-if="isLoading" class="loading">
            Загрузка пользователей...
          </div>
          
          <div v-else-if="error" class="error">
            {{ error }}
          </div>
          
          <div v-else class="users-list">
            <div v-for="user in users" :key="user.id" class="user-card">
              <div class="user-info">
                <h3>{{ user.username }}</h3>
                <p>{{ user.email }}</p>
                <span class="role-badge" :class="getRoleClass(user.role_level)">
                  {{ getRoleText(user.role_level) }}
                </span>
                <span class="game-role">{{ getGameRoleText(user.role) }}</span>
              </div>
              
              <div class="user-actions">
                <button 
                  v-if="user.role_level === 1" 
                  @click="promoteUser(user.id)"
                  class="btn btn-primary"
                >
                  Повысить до админа
                </button>
                <button 
                  @click="toggleUserStatus(user)"
                  :class="['btn', user.is_active ? 'btn-warning' : 'btn-success']"
                >
                  {{ user.is_active ? 'Деактивировать' : 'Активировать' }}
                </button>
                <button 
                  @click="deleteUser(user.id)"
                  class="btn btn-danger"
                >
                  Удалить
                </button>
              </div>
            </div>
          </div>
        </section>
      </div>
    </div>
  </ProtectedRoute>
</template>

<script>
import { useAuth } from '../composables/useAuth'
import { ref, onMounted } from 'vue'
import ProtectedRoute from '../components/ProtectedRoute.vue'

export default {
  name: 'AdminPanel',
  components: {
    ProtectedRoute
  },
  setup() {
    const { api } = useAuth()
    const users = ref([])
    const isLoading = ref(false)
    const error = ref('')

    const fetchUsers = async () => {
      isLoading.value = true
      error.value = ''
      
      try {
        const response = await api.get('/auth/users')
        users.value = response.data
      } catch (err) {
        error.value = err.response?.data?.detail || 'Ошибка загрузки пользователей'
      } finally {
        isLoading.value = false
      }
    }

    const promoteUser = async (userId) => {
      try {
        await api.post(`/auth/users/${userId}/promote`)
        await fetchUsers() // Обновляем список
      } catch (err) {
        error.value = err.response?.data?.detail || 'Ошибка повышения пользователя'
      }
    }

    const toggleUserStatus = async (user) => {
      try {
        await api.put(`/auth/users/${user.id}`, {
          is_active: !user.is_active
        })
        await fetchUsers() // Обновляем список
      } catch (err) {
        error.value = err.response?.data?.detail || 'Ошибка изменения статуса'
      }
    }

    const deleteUser = async (userId) => {
      if (!confirm('Вы уверены, что хотите удалить этого пользователя?')) {
        return
      }
      
      try {
        await api.delete(`/auth/users/${userId}`)
        await fetchUsers() // Обновляем список
      } catch (err) {
        error.value = err.response?.data?.detail || 'Ошибка удаления пользователя'
      }
    }

    const getRoleText = (roleLevel) => {
      return roleLevel === 2 ? 'Администратор' : 'Пользователь'
    }

    const getRoleClass = (roleLevel) => {
      return roleLevel === 2 ? 'role-admin' : 'role-user'
    }

    const getGameRoleText = (gameRole) => {
      const roleMap = {
        warrior: 'Воин',
        mage: 'Маг',
        rogue: 'Разбойник',
        ranger: 'Следопыт',
        admin: 'Администратор'
      }
      return roleMap[gameRole] || gameRole
    }

    onMounted(() => {
      fetchUsers()
    })

    return {
      users,
      isLoading,
      error,
      promoteUser,
      toggleUserStatus,
      deleteUser,
      getRoleText,
      getRoleClass,
      getGameRoleText
    }
  }
}
</script>

<style scoped>
.admin-panel {
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.admin-sections {
  margin-top: 2rem;
}

.users-section {
  background: var(--bg-800);
  padding: 1.5rem;
  border-radius: 8px;
  margin-bottom: 2rem;
}

.users-list {
  display: grid;
  gap: 1rem;
  margin-top: 1rem;
}

.user-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
  background: var(--bg-700);
  border-radius: 6px;
  border: 1px solid var(--bg-600);
}

.user-info h3 {
  margin: 0 0 0.5rem 0;
  color: var(--text-100);
}

.user-info p {
  margin: 0 0 0.5rem 0;
  color: var(--text-300);
  font-size: 0.9rem;
}

.role-badge {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 500;
  margin-right: 0.5rem;
}

.role-admin {
  background-color: #e74c3c;
  color: white;
}

.role-user {
  background-color: #3498db;
  color: white;
}

.game-role {
  color: var(--text-200);
  font-size: 0.9rem;
}

.user-actions {
  display: flex;
  gap: 0.5rem;
}

.btn {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: background-color 0.2s;
}

.btn-primary {
  background-color: #3498db;
  color: white;
}

.btn-primary:hover {
  background-color: #2980b9;
}

.btn-success {
  background-color: #27ae60;
  color: white;
}

.btn-success:hover {
  background-color: #229954;
}

.btn-warning {
  background-color: #f39c12;
  color: white;
}

.btn-warning:hover {
  background-color: #e67e22;
}

.btn-danger {
  background-color: #e74c3c;
  color: white;
}

.btn-danger:hover {
  background-color: #c0392b;
}

.loading, .error {
  text-align: center;
  padding: 2rem;
  color: var(--text-300);
}

.error {
  color: #e74c3c;
}
</style>
