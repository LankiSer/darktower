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
          <option value="warrior">Воин</option>
          <option value="mage">Маг</option>
          <option value="rogue">Разбойник</option>
          <option value="ranger">Следопыт</option>
        </select>
      </label>
      <button class="btn" type="submit" :disabled="isLoading">
        {{ isLoading ? 'Регистрация...' : 'Зарегистрироваться' }}
      </button>
      <p v-if="error" class="error">{{ error }}</p>
    </form>
    <p class="login-link">
      Уже есть аккаунт? <router-link to="/login">Войти</router-link>
    </p>
  </div>
</template>

<script>
import { useAuth } from '../../composables/useAuth'
import { ref } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'Register',
  setup() {
    const { register, isLoading, error, clearError } = useAuth()
    const router = useRouter()
    const form = ref({ 
      username: '', 
      email: '', 
      password: '', 
      role: 'warrior' 
    })

    const submit = async () => {
      clearError()
      const result = await register(form.value)
      if (result.success) {
        router.push('/login')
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
.form__input { width:100%; padding:8px; margin-top:6px; border-radius:6px; border:1px solid var(--bg-700); }
.btn { margin-top:12px; padding:10px 14px; border-radius:8px; background:var(--accent-500); color:var(--text-100); border:none; cursor:pointer; }
.error { color: #ffbaba; margin-top:8px; }
</style>
