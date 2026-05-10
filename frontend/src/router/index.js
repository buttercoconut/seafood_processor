import { createRouter, createWebHistory } from 'vue-router';
import ProductList from '../components/ProductList.vue';
import ProductView from '../views/ProductView.vue';

const routes = [
  { path: '/', name: 'Home', component: ProductList },
  { path: '/product/:id', name: 'ProductView', component: ProductView, props: true },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
