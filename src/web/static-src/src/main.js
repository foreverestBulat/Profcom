// import './assets/main.css'

import { createApp } from 'vue'
import App from './App.vue'
import Generator from './Generator.vue'
import Profile from './Profile.vue'
// import Profile from './Profile.vue'

createApp(App).mount('#app')
createApp(Generator).mount('#generator')
createApp(Profile).mount('#profile')