<template>
  <div class="login">
    <h2>Login</h2>
    <form @submit.prevent="login">
      <div>
        <label for="username">Username:</label>
        <input v-model="username" type="text" id="username" required>
      </div>
      <div>
        <label for="password">Password:</label>
        <input v-model="password" type="password" id="password" required>
      </div>
      <button type="submit">Login</button>
    </form>
    <p v-if="error">{{ error }}</p>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'Login',
  data() {
    return {
      username: '',
      password: '',
      error: ''
    }
  },
  methods: {
    async login() {
      try {
        console.log('Attempting login...')
        const response = await axios.post('https://vigilant-space-trout-gxpp94v4693p955-8000.app.github.dev/auth/token', {
          username: this.username,
          password: this.password
        })
        console.log('Login response:', response.data)
        localStorage.setItem('token', response.data.access_token)
        console.log('Token set, router available:', !!this.$router)
        console.log('Navigating to /provision')
        try {
          await this.$router.push('/provision')
          console.log('Navigation completed')
        } catch (navError) {
          console.error('Navigation error:', navError)
          // Fallback: try window.location
          window.location.hash = '#/provision'
        }
      } catch (error) {
        console.error('Login error:', error)
        this.error = 'Login failed'
      }
    }
  }
}
</script>

<style scoped>
.login {
  max-width: 300px;
  margin: 0 auto;
  padding: 20px;
}
form div {
  margin-bottom: 10px;
}
label {
  display: block;
}
input {
  width: 100%;
}
button {
  width: 100%;
  padding: 10px;
}
</style>