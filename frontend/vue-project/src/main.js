// import './assets/jquery-3.2.1.slim.min'
// import './assets/popper.min.js'
// import './assets/bootstrap.min.js'
// import './assets/bootstrap.min.js.map'
import './assets/bootstrap.min.css'
// import './assets/jquery-latest.min.js'

import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'

const app = createApp(App)

app.use(createPinia())
app.use(router)

app.mount('#app')
