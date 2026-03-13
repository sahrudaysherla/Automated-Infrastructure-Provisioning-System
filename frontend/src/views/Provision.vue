<template>
  <div class="provision">
    <h2>Provision Resources</h2>
    <button @click="provision('ec2')">Provision EC2 Instance</button>
    <button @click="destroy" style="background-color: red;">Destroy All Resources</button>
    <p v-if="message">{{ message }}</p>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'Provision',
  data() {
    return {
      message: ''
    }
  },
  methods: {
    async provision(resource) {
      const token = localStorage.getItem('token')
      if (!token) {
        this.message = 'Please login first'
        return
      }
      try {
        const response = await axios.post('https://vigilant-space-trout-gxpp94v4693p955-8000.app.github.dev/provisioning/provision', { resource_type: resource }, {
          headers: {
            Authorization: `Bearer ${token}`
          }
        })
        this.message = response.data.message
      } catch (error) {
        this.message = error.response?.data?.detail || 'Provisioning failed'
      }
    },
    async destroy() {
      const token = localStorage.getItem('token')
      if (!token) {
        this.message = 'Please login first'
        return
      }
      try {
        const response = await axios.post('https://vigilant-space-trout-gxpp94v4693p955-8000.app.github.dev/provisioning/destroy', {}, {
          headers: {
            Authorization: `Bearer ${token}`
          }
        })
        this.message = response.data.message
      } catch (error) {
        this.message = error.response?.data?.detail || 'Destroy failed'
      }
    }
  }
}
</script>

<style scoped>
.provision {
  padding: 20px;
}
button {
  margin: 10px;
  padding: 10px 20px;
}
</style>