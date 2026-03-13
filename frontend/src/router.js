import { createRouter, createWebHashHistory } from 'vue-router'
import Home from './views/Home.vue'
import Login from './views/Login.vue'
import Provision from './views/Provision.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home
  },
  {
    path: '/login',
    name: 'Login',
    component: Login
  },
  {
    path: '/provision',
    name: 'Provision',
    component: Provision
  }
]

const router = createRouter({
  history: createWebHashHistory(),
  routes
})

export default router