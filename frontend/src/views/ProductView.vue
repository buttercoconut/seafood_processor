<template>
  <div class="product-view">
    <h1>{{ product.name }}</h1>
    <p>Production Date: {{ product.production_date }}</p>
    <p>Ingredients:</p>
    <ul>
      <li v-for="ing in product.ingredients" :key="ing.id">
        {{ ing.name }} ({{ ing.quantity }} {{ ing.unit }})
      </li>
    </ul>
    <p>Quality Checks:</p>
    <ul>
      <li v-for="qc in product.quality_checks" :key="qc.id">
        {{ qc.check_date }} - {{ qc.result }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import api from '../services/api';

const route = useRoute();
const product = ref({});

const fetchProduct = async () => {
  try {
    const res = await api.getProduct(route.params.id);
    product.value = res.data;
  } catch (err) {
    console.error(err);
  }
};

onMounted(fetchProduct);
</script>

<style scoped>
.product-view {
  padding: 1rem;
}
</style>
