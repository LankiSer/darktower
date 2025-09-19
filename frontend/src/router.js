import { createRouter, createWebHistory } from 'vue-router'
import Register from './pages/Auth/Register.vue'
import Login from './pages/Auth/Login.vue'
import MainWorld from './pages/MainWorld.vue'
import AdminPanel from './pages/AdminPanel.vue'

const routes = [
  { path: '/', component: MainWorld },
  { path: '/register', component: Register },
  { path: '/login', component: Login },
  { path: '/admin', component: AdminPanel },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
