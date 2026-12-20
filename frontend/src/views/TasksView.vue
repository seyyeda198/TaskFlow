
<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const tasks = ref([])
const loading = ref(true)
const error = ref('')
const showForm = ref(false)
const saving = ref(false)
const success = ref('')
const editingId = ref(null)

const emptyForm = () => ({
  title: '',
  description: '',
  priority: 'Medium',
  due_date: '',
  status: 'Pending',
})

const form = ref(emptyForm())

const fetchTasks = async () => {
  try {
    const response = await api.get('tasks/')
    tasks.value = response.data
  } catch (err) {
    error.value = 'Unable to load tasks.'
    console.error(err)
  } finally {
    loading.value = false
  }
}

const addTask = async () => {
  saving.value = true
  error.value = ''
  success.value = ''

  try {
    const response = await api.post('tasks/', form.value)

    tasks.value.unshift(response.data)
    form.value = emptyForm()
    showForm.value = false
    success.value = 'Task added successfully!'
  } catch (err) {
    console.error(err)
    error.value = err.response?.data
      ? JSON.stringify(err.response.data)
      : 'Unable to add task.'
  } finally {
    saving.value = false
  }
}

const editTask = (task) => {
  editingId.value = task.id

  form.value = {
    title: task.title,
    description: task.description,
    priority: task.priority,
    due_date: task.due_date,
    status: task.status,
  }

  showForm.value = true
  success.value = ''
  error.value = ''
}

const updateTask = async () => {
  saving.value = true
  error.value = ''
  success.value = ''

  try {
    const response = await api.put(
      `tasks/${editingId.value}/`,
      form.value
    )

    const index = tasks.value.findIndex(
      task => task.id === editingId.value
    )

    if (index !== -1) {
      tasks.value[index] = response.data
    }

    editingId.value = null
    form.value = emptyForm()
    showForm.value = false
    success.value = 'Task updated successfully!'
  } catch (err) {
    console.error(err)
    error.value = err.response?.data
      ? JSON.stringify(err.response.data)
      : 'Unable to update task.'
  } finally {
    saving.value = false
  }
}

const deleteTask = async (id) => {
  const confirmed = window.confirm(
    'Are you sure you want to delete this task?'
  )

  if (!confirmed) return

  error.value = ''
  success.value = ''

  try {
    await api.delete(`tasks/${id}/`)

    tasks.value = tasks.value.filter(
      task => task.id !== id
    )

    success.value = 'Task deleted successfully!'
  } catch (err) {
    console.error(err)
    error.value = 'Unable to delete task.'
  }
}

const cancelForm = () => {
  showForm.value = false
  editingId.value = null
  form.value = emptyForm()
  error.value = ''
}

onMounted(fetchTasks)
</script>

<template>
  <section class="tasks-page">

    <div class="page-header">
      <div>
        <h1>My Tasks</h1>
        <p>Manage and track your daily activities.</p>
      </div>

      <button class="add-btn" @click="cancelForm(); showForm = true">
        + Add New Task
      </button>
    </div>

    <div v-if="success" class="success">{{ success }}</div>
    <div v-if="error" class="error">{{ error }}</div>

    <form
      v-if="showForm"
      class="task-form"
      @submit.prevent="editingId ? updateTask() : addTask()"
    >
      <h2>{{ editingId ? 'Edit Task' : 'Create New Task' }}</h2>

      <label>Task Title</label>
      <input v-model="form.title" type="text"
        required maxlength="200" />

      <label>Description</label>
      <textarea v-model="form.description" required></textarea>

      <div class="form-row">
        <div>
          <label>Priority</label>
          <select v-model="form.priority">
            <option>Low</option>
            <option>Medium</option>
            <option>High</option>
          </select>
        </div>

        <div>
          <label>Due Date</label>
          <input v-model="form.due_date" type="date" required />
        </div>
      </div>

      <label>Status</label>
      <select v-model="form.status">
        <option>Pending</option>
        <option>Done</option>
      </select>

      <div class="form-actions">
        <button class="submit-btn" type="submit" :disabled="saving">
          {{ saving ? 'Saving...' : editingId ? 'Update Task' : 'Save Task' }}
        </button>

        <button class="cancel-btn" type="button" @click="cancelForm">
          Cancel
        </button>
      </div>
    </form>

    <div v-if="loading" class="message">Loading tasks...</div>

    <div v-else-if="tasks.length" class="task-grid">
      <article v-for="task in tasks" :key="task.id" class="task-card">

        <div class="card-top">
          <span class="priority" :class="task.priority.toLowerCase()">
            {{ task.priority }}
          </span>

          <span class="status" :class="task.status.toLowerCase()">
            {{ task.status }}
          </span>
        </div>

        <h3>{{ task.title }}</h3>
        <p class="description">{{ task.description }}</p>

        <div class="card-footer">
          <span>Due date</span>
          <strong>{{ task.due_date }}</strong>
        </div>

        <div class="card-actions">
          <button class="edit-btn" @click="editTask(task)">
            Edit
          </button>

          <button class="delete-btn" @click="deleteTask(task.id)">
            Delete
          </button>
        </div>

      </article>
    </div>

    <div v-else-if="!loading" class="message">
      No tasks available. Create your first task!
    </div>

  </section>
</template>

<style scoped>
.tasks-page {
  max-width: 1100px;
  margin: auto;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 35px;
  gap: 15px;
}

h1 { font-size: 32px; margin-bottom: 8px; }

.page-header p, .description { color: #64748b; }

.add-btn, .submit-btn, .edit-btn, .delete-btn, .cancel-btn {
  border: none;
  padding: 11px 18px;
  border-radius: 8px;
  cursor: pointer;
  font-weight: bold;
}

.add-btn, .submit-btn {
  background: #2563eb;
  color: white;
}

.task-form {
  background: white;
  padding: 28px;
  border-radius: 14px;
  margin-bottom: 30px;
  box-shadow: 0 5px 20px #17255412;
}

.task-form h2 { margin-bottom: 22px; }

.task-form label {
  display: block;
  font-weight: 600;
  margin: 15px 0 8px;
}

.task-form input,
.task-form textarea,
.task-form select {
  width: 100%;
  padding: 12px;
  border: 1px solid #cbd5e1;
  border-radius: 7px;
  font: inherit;
}

.task-form textarea { min-height: 90px; resize: vertical; }

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.form-actions {
  display: flex;
  gap: 12px;
  margin-top: 22px;
}

.cancel-btn { background: #e2e8f0; color: #334155; }

button:disabled { opacity: 0.6; cursor: not-allowed; }

.task-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 22px;
}

.task-card {
  background: white;
  padding: 25px;
  border-radius: 14px;
  box-shadow: 0 5px 20px #1725540c;
  border: 1px solid #e2e8f0;
}

.card-top {
  display: flex;
  justify-content: space-between;
  margin-bottom: 22px;
}

.priority, .status {
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: bold;
}

.low { background: #dcfce7; color: #15803d; }
.medium { background: #fef3c7; color: #a16207; }
.high { background: #fee2e2; color: #b91c1c; }
.pending { background: #ffedd5; color: #c2410c; }
.done { background: #dcfce7; color: #15803d; }

.task-card h3 { font-size: 21px; margin-bottom: 10px; }

.description { line-height: 1.6; min-height: 45px; }

.card-footer {
  display: flex;
  justify-content: space-between;
  border-top: 1px solid #e2e8f0;
  padding-top: 18px;
  margin-top: 22px;
  font-size: 13px;
}

.card-actions {
  display: flex;
  gap: 12px;
  margin-top: 20px;
}

.edit-btn { background: #dbeafe; color: #1d4ed8; }
.delete-btn { background: #fee2e2; color: #b91c1c; }

.success, .error, .message {
  padding: 15px;
  border-radius: 8px;
  margin-bottom: 20px;
}

.success { background: #dcfce7; color: #15803d; }
.error { background: #fee2e2; color: #b91c1c; }
.message { text-align: center; background: white; }

@media (max-width: 650px) {
  .task-grid, .form-row { grid-template-columns: 1fr; }
  .page-header { align-items: flex-start; flex-direction: column; }
}
</style>
