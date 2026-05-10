<template>
  <div class="product-list">
    <h1>Product List</h1>
    <ul>
      <li v-for="product in products" :key="product.id">
        <router-link :to="{ name: 'ProductView', params: { id: product.id } }">
          {{ product.name }} - {{ product.production_date }}
        </router-link>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api from '../services/api';

const products = ref([]);

const fetchProducts = async () => {
  try {
    const response = await api.getProducts();
    products.value = response.data;
  } catch (err) {
    console.error('Failed to fetch products', err);
  }
};

onMounted(fetchProducts);
</script>

<style scoped>
.product-list {
  padding: 1rem;
}
</style>
