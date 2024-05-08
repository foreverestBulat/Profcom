import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/source',
      name: 'source',
      component: () => import('../views/SourceView.vue')
    },
    {
      path: '/table/:table',
      name: 'table',
      component: () => import('../views/TableView.vue'),
      // props: (route)
    },
    {
      path: '/auth',
      name: 'auth',
      component: () => import('../views/AuthView.vue')
    }
  ]
})

export default router
