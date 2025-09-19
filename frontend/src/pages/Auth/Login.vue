<template>
  <div class="container auth">
    <h2>Вход</h2>
    <form @submit.prevent="submit" class="form">
      <label class="form__label">Имя пользователя
        <input v-model="form.username" class="form__input" required />
      </label>
      <label class="form__label">Пароль
        <input v-model="form.password" type="password" class="form__input" required />
      </label>
      <button class="btn" type="submit" :disabled="isLoading">
        {{ isLoading ? 'Вход...' : 'Войти' }}
      </button>
      <p v-if="error" class="error">{{ error }}</p>
    </form>
    <p class="register-link">
      Нет аккаунта? <router-link to="/register">Зарегистрироваться</router-link>
    </p>
  </div>
</template>

<script>
import { useAuth } from '../../composables/useAuth'
import { ref } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'Login',
  setup() {
    const { login, isLoading, error, clearError } = useAuth()
    const router = useRouter()
    const form = ref({ username: '', password: '' })

    const submit = async () => {
      clearError()
      const result = await login(form.value.username, form.value.password)
      if (result.success) {
        router.push('/')
      }
    }

    return {
      form,
      submit,
      isLoading,
      error
    }
  }
}
</script>

<style scoped>
.auth { padding: 24px; max-width:480px; margin:0 auto; }
.form__label { display:block; margin-bottom:12px; }
.form__input { width:100%; padding:8px; margin-top:6px; border-radius:6px; border:1px solid var(--bg-700);color: black; }
.btn { margin-top:12px; padding:10px 14px; border-radius:8px; background:var(--accent-500); color:var(--text-100); border:none; cursor:pointer; }
.error { color: #ffbaba; margin-top:8px; }
</style>
