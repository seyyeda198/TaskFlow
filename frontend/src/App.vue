
<script setup>
import { RouterLink, RouterView } from 'vue-router'
</script>

<template>
  <div class="app-layout">

    <header class="navbar">
      <RouterLink to="/" class="brand">
        <span class="brand-icon">T</span>
        TaskFlow
      </RouterLink>

      <nav>
        <RouterLink to="/">Home</RouterLink>
        <RouterLink to="/tasks">My Tasks</RouterLink>
      </nav>
    </header>

    <main class="main-content">
      <RouterView />
    </main>

    <footer class="footer">
      © 2026 TaskFlow. Manage your work smarter.
    </footer>

  </div>
</template>

<style>
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: Arial, sans-serif;
  background: #f5f7fb;
  color: #172554;
}

.app-layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.navbar {
  height: 72px;
  background: #172554;
  color: white;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 7%;
}

.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  color: white;
  text-decoration: none;
  font-size: 23px;
  font-weight: bold;
}

.brand-icon {
  background: #3b82f6;
  padding: 7px 12px;
  border-radius: 9px;
}

.navbar nav {
  display: flex;
  gap: 28px;
}

.navbar nav a {
  color: #cbd5e1;
  text-decoration: none;
  font-weight: 500;
}

.navbar nav a.router-link-exact-active {
  color: white;
}

.main-content {
  flex: 1;
  width: 100%;
  padding: 35px 7%;
}

.footer {
  text-align: center;
  padding: 20px;
  color: #64748b;
  font-size: 13px;
}

@media (max-width: 600px) {
  .navbar {
    padding: 0 4%;
  }

  .navbar nav {
    gap: 12px;
    font-size: 13px;
  }

  .main-content {
    padding: 25px 4%;
  }
}
</style>
