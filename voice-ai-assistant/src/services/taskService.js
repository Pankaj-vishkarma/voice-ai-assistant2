import { api } from "./api"


// -----------------------------
// Get All Tasks
// -----------------------------
export const getTasks = async () => {

  try {

    const res = await api.get("/api/tasks")

    if (res.data?.success) {
      return res.data.tasks || []
    }

    return []

  } catch (error) {

    console.error("Error fetching tasks", error)

    return []

  }

}


// -----------------------------
// Create Task
// -----------------------------
export const createTask = async (task) => {

  try {

    const res = await api.post("/api/tasks", task)

    if (res.data?.success) {
      return res.data.task
    }

    return null

  } catch (error) {

    console.error("Error creating task", error)

    throw error

  }

}


// -----------------------------
// Delete Task
// -----------------------------
export const deleteTask = async (id) => {

  try {

    const res = await api.delete(`/api/tasks/${id}`)

    if (res.data?.success) {
      return res.data.result
    }

    return {
      error: true,
      message: "Delete failed"
    }

  } catch (error) {

    console.error("Delete failed", error)

    return {
      error: true,
      message: "Network error. Backend may be offline."
    }

  }

}


// -----------------------------
// Update Task
// -----------------------------
export const updateTask = async (id, task) => {

  try {

    const res = await api.put(`/api/tasks/${id}`, {
      task
    })

    if (res.data?.success) {
      return res.data.result
    }

    return null

  } catch (error) {

    console.error("Error updating task", error)

    throw error

  }

}


// -----------------------------
// Complete Task
// -----------------------------
export const completeTask = async (id) => {

  try {

    const res = await api.put(`/api/tasks/${id}/complete`)

    if (res.data?.success) {
      return res.data.result
    }

    return null

  } catch (error) {

    console.error("Error completing task", error)

    throw error

  }

}


// -----------------------------
// Search Tasks
// -----------------------------
export const searchTasks = async (query) => {

  try {

    const res = await api.get(`/api/tasks/search?query=${encodeURIComponent(query)}`)

    if (res.data?.success) {
      return res.data.tasks || []
    }

    return []

  } catch (error) {

    console.error("Error searching tasks", error)

    return []

  }

}


// -----------------------------
// Get Completed Tasks
// -----------------------------
export const getCompletedTasks = async () => {

  try {

    const res = await api.get("/api/tasks/completed")

    if (res.data?.success) {
      return res.data.tasks || []
    }

    return []

  } catch (error) {

    console.error("Error fetching completed tasks", error)

    return []

  }

}


// -----------------------------
// Get Pending Tasks
// -----------------------------
export const getPendingTasks = async () => {

  try {

    const res = await api.get("/api/tasks/pending")

    if (res.data?.success) {
      return res.data.tasks || []
    }

    return []

  } catch (error) {

    console.error("Error fetching pending tasks", error)

    return []

  }

}