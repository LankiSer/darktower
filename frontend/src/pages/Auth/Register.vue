<template>
  <div class="container auth">
    <h2>Регистрация</h2>
    <form @submit.prevent="submit" class="form">
      <label class="form__label">Имя пользователя
        <input v-model="form.username" class="form__input" required />
      </label>
      <label class="form__label">Email
        <input v-model="form.email" type="email" class="form__input" required />
      </label>
      <label class="form__label">Пароль
        <input v-model="form.password" type="password" class="form__input" required />
      </label>
      <label class="form__label">Роль
        <select v-model="form.role" class="form__input">
          <option value="warrior">Warrior</option>
          <option value="mage">Mage</option>
          <option value="rogue">Rogue</option>
          <option value="ranger">Ranger</option>
        </select>
      </label>
      <button class="btn" type="submit">Зарегистрироваться</button>
      <p v-if="error" class="error">{{ error }}</p>
    </form>
  </div>
</template>

<script>
import axios from 'axios'
export default {
  data() {
    return {
      form: { username: '', email: '', password: '', role: 'warrior' },
      error: ''
    }
  },
  methods: {
    async submit() {
      try {
        this.error = ''
        const res = await axios.post(import.meta.env.VITE_API_BASE + '/auth/register', this.form)
        // on success redirect to login
        this.$router.push('/login')
      } catch (e) {
        this.error = e?.response?.data?.detail || 'Ошибка'
      }
    }
  }
}
</script>

<style scoped>
.auth { padding: 24px; max-width:480px; margin:0 auto; }
.form__label { display:block; margin-bottom:12px; }
.form__input { width:100%; padding:8px; margin-top:6px; border-radius:6px; border:1px solid var(--bg-700); }
.btn { margin-top:12px; padding:10px 14px; border-radius:8px; background:var(--accent-500); color:var(--text-100); border:none; cursor:pointer; }
.error { color: #ffbaba; margin-top:8px; }
</style>
