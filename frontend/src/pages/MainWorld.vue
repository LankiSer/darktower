<template>
  <div class="container">
    <h2>Главный экран мира — DarkTower</h2>
    <p>Здесь позже будет лента/карта игрока. Пока: отображается статус авторизации.</p>
    <p v-if="user">Вы вошли как: <strong>{{ user.username }}</strong> ({{ user.role }})</p>
    <p v-else>Не авторизован.</p>
  </div>
</template>

<script>
import axios from 'axios'
export default {
  data() {
    return { user: null }
  },
  async mounted() {
    const token = localStorage.getItem('token')
    if (!token) return
    try {
      // простой вызов, сервер не реализовал /me; so decode token client-side is beyond scope
      // placeholder: you can implement /users/me on backend later
      this.user = { username: 'you', role: 'unknown' }
    } catch (e) {
      console.error(e)
    }
  }
}
</script>

<style scoped>
.container { padding: 24px; }
</style>
