
<script setup>
import { RouterLink } from 'vue-router'
</script>

<template>
  <section class="hero">
    <div class="hero-content">
      <span class="tag">WELCOME TO TASKFLOW</span>

      <h1>
        Organize Your Work.
        <span>Achieve More.</span>
      </h1>

      <p>
        Manage your daily tasks, track your progress,
        and stay productive with TaskFlow.
      </p>

      <div class="actions">
        <RouterLink to="/tasks" class="primary-btn">
          View My Tasks
        </RouterLink>

        <a href="#features" class="secondary-btn">
          Explore Features
        </a>
      </div>
    </div>

    <div class="hero-card">
      <div class="card-header">
        <span>My Productivity</span>
        <span class="status">Active</span>
      </div>

      <div class="illustration">✓</div>

      <h3>Stay Focused!</h3>
      <p>Small steps lead to big achievements.</p>

      <div class="progress">
        <div></div>
      </div>

      <small>Keep moving forward</small>
    </div>
  </section>

  <section id="features" class="features">
    <h2>Everything You Need</h2>
    <p class="subtitle">Simple tools to manage your everyday work.</p>

    <div class="feature-grid">
      <div class="feature">
        <span>📋</span>
        <h3>Task Management</h3>
        <p>Create and organize all your tasks in one place.</p>
      </div>

      <div class="feature">
        <span>🎯</span>
        <h3>Track Progress</h3>
        <p>Monitor pending and completed tasks easily.</p>
      </div>

      <div class="feature">
        <span>⚡</span>
        <h3>Stay Productive</h3>
        <p>Plan your work and achieve your daily goals.</p>
      </div>
    </div>
  </section>
</template>

<style scoped>
.hero {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 50px;
  padding: 65px 0;
}

.hero-content {
  max-width: 600px;
}

.tag {
  color: #2563eb;
  font-size: 13px;
  font-weight: bold;
  letter-spacing: 2px;
}

h1 {
  font-size: clamp(36px, 5vw, 55px);
  line-height: 1.2;
  margin: 22px 0;
}

h1 span {
  display: block;
  color: #2563eb;
}

.hero-content > p,
.subtitle {
  color: #64748b;
  line-height: 1.8;
}

.actions {
  display: flex;
  gap: 15px;
  margin-top: 30px;
  flex-wrap: wrap;
}

.primary-btn,
.secondary-btn {
  padding: 13px 22px;
  border-radius: 8px;
  text-decoration: none;
  font-weight: bold;
}

.primary-btn {
  background: #2563eb;
  color: white;
}

.secondary-btn {
  border: 1px solid #cbd5e1;
  color: #172554;
}

.hero-card {
  background: white;
  border-radius: 18px;
  padding: 30px;
  width: 320px;
  min-width: 260px;
  box-shadow: 0 10px 35px #17255412;
  text-align: center;
}

.card-header {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
}

.status {
  color: #16a34a;
}

.illustration {
  margin: 35px auto 20px;
  width: 75px;
  height: 75px;
  background: #dbeafe;
  color: #2563eb;
  border-radius: 50%;
  display: grid;
  place-items: center;
  font-size: 40px;
}

.hero-card p,
.hero-card small {
  color: #64748b;
}

.progress {
  height: 8px;
  background: #e2e8f0;
  border-radius: 10px;
  margin: 25px 0 12px;
}

.progress div {
  width: 75%;
  height: 100%;
  background: #2563eb;
  border-radius: 10px;
}

.features {
  text-align: center;
  padding: 35px 0 65px;
}

.features h2 {
  font-size: 30px;
}

.feature-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
  margin-top: 35px;
}

.feature {
  background: white;
  padding: 28px 20px;
  border-radius: 12px;
  box-shadow: 0 5px 20px #1725540b;
}

.feature span {
  font-size: 30px;
}

.feature p {
  color: #64748b;
  line-height: 1.6;
}

@media (max-width: 750px) {
  .hero {
    flex-direction: column;
    align-items: stretch;
  }

  .hero-card {
    width: 100%;
  }

  .feature-grid {
    grid-template-columns: 1fr;
  }
}
</style>
