<template>
  <div class="min-h-screen bg-gray-100 p-8">
    <h1 class="text-3xl font-bold mb-6 text-gray-900">Energy Forecast Dashboard</h1>

    <div v-if="loading" class="text-lg text-gray-600">Loading forecast data...</div>

    <div v-else>
      <Line :data="chartData" :options="chartOptions" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { Line } from "vue-chartjs";
import {
  Chart as ChartJS,
  LineElement,
  PointElement,
  LinearScale,
  Title,
  CategoryScale,
  Tooltip,
  Legend,
} from "chart.js";

ChartJS.register(LineElement, PointElement, LinearScale, Title, CategoryScale, Tooltip, Legend);

const loading = ref(true);
const chartData = ref(null);

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { display: true },
  },
};

async function fetchForecast() {
  try {
    const response = await fetch("http://127.0.0.1:8000/forecast");
    const data = await response.json();

    const past = data.past_values || [];
    const future = data.forecast_values || [];

    chartData.value = {
      labels: [
        ...past.map((_, i) => `T-${past.length - i}`),
        ...future.map((_, i) => `F+${i + 1}`),
      ],
      datasets: [
        {
          label: "Past Power Consumption",
          data: past,
          borderColor: "blue",
          tension: 0.4,
        },
        {
          label: "Forecast",
          data: [...Array(past.length).fill(null), ...future],
          borderColor: "orange",
          borderDash: [5, 5],
          tension: 0.4,
        },
      ],
    };

    loading.value = false;
  } catch (error) {
    console.error("Error loading forecast:", error);
  }
}

onMounted(fetchForecast);
</script>

<style scoped>
div { height: 500px; }
</style>
