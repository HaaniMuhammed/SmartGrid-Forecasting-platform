import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: "/forecast",
      name: "ForecastDashboard",
      component: () => import("../pages/ForecastDashboard.vue"),
    }
  ],
})

export default router
