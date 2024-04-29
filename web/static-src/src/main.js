// import './assets/main.css'

import { createApp } from 'vue'
import App from './App.vue'
import Generator from './Generator.vue'
import UniversityForm from "@/components/uniform/UniversityForm.vue";

// createApp(App).mount('#app')

generator = createApp(Generator).mount('#generator')
// generator.mixin({
//     methods: {
//         test() {
//             console.log('test')
//         }
//     }
// })

universityForm = createApp(UniversityForm).mount("#university-form")

