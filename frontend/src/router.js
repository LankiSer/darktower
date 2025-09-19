import { createRouter, createWebHistory } from 'vue-router'
import Register from './pages/Auth/Register.vue'
import Login from './pages/Auth/Login.vue'
import MainWorld from './pages/MainWorld.vue'

const routes = [
  { path: '/', component: MainWorld },
  { path: '/register', component: Register },
  { path: '/login', component: Login },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
