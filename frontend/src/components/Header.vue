<template>
  <header class="header">
    <div class="container header__inner">
      <h1 class="logo">DarkTower</h1>
      <nav>
        <router-link to="/">Мир</router-link>
        
        <!-- Показываем для неавторизованных пользователей -->
        <template v-if="!isAuthenticated">
          <router-link to="/register">Регистрация</router-link>
          <router-link to="/login">Вход</router-link>
        </template>
        
        <!-- Показываем для авторизованных пользователей -->
        <template v-else>
          <span class="user-info">
            Привет, {{ user.username }}!
            <span class="role-badge" :class="roleClass">{{ roleText }}</span>
          </span>
          <router-link v-if="isAdmin" to="/admin">Админ</router-link>
          <button @click="logout" class="logout-btn">Выйти</button>
        </template>
      </nav>
    </div>
  </header>
</template>

<script>
import { useAuth } from '../composables/useAuth'
import { computed } from 'vue'

export default {
  name: 'Header',
  setup() {
    const { user, isAuthenticated, isAdmin, logout } = useAuth()
    
    const roleText = computed(() => {
      if (!user.value) return ''
      const roleMap = {
        warrior: 'Воин',
        mage: 'Маг',
        rogue: 'Разбойник',
        ranger: 'Следопыт',
        admin: 'Администратор'
      }
      return roleMap[user.value.role] || user.value.role
    })
    
    const roleClass = computed(() => {
      if (!user.value) return ''
      return {
        'role-admin': user.value.role_level === 2,
        'role-user': user.value.role_level === 1
      }
    })

    return {
      user,
      isAuthenticated,
      isAdmin,
      logout,
      roleText,
      roleClass
    }
  }
}
</script>

<style scoped>
.header { 
  background: var(--bg-900); 
  color: var(--text-100); 
  padding: 12px 0; 
}

.header__inner { 
  display: flex; 
  justify-content: space-between; 
  align-items: center; 
}

.logo { 
  font-weight: 700; 
}

nav { 
  display: flex; 
  align-items: center; 
  gap: 12px; 
}

nav a { 
  color: inherit; 
  text-decoration: none; 
  padding: 8px 12px;
  border-radius: 4px;
  transition: background-color 0.2s;
}

nav a:hover {
  background-color: var(--bg-700);
}

.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.9rem;
}

.role-badge {
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 500;
}

.role-admin {
  background-color: #e74c3c;
  color: white;
}

.role-user {
  background-color: #3498db;
  color: white;
}

.logout-btn {
  background: none;
  border: 1px solid var(--text-300);
  color: var(--text-100);
  padding: 8px 12px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
}

.logout-btn:hover {
  background-color: var(--bg-700);
  border-color: var(--text-100);
}
</style>
