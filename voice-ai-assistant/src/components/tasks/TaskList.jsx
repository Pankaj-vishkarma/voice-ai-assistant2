"use client"

import { useState, useEffect } from "react"
import useTasks from "../../hooks/useTasks"
import TaskItem from "./TaskItem"
import { deleteTask } from "../../services/taskService"

export default function TaskList() {

  const {
    tasks,
    refreshTasks,
    loading,
    searchTaskList,
    loadCompletedTasks,
    loadPendingTasks
  } = useTasks()

  const [localTasks, setLocalTasks] = useState([])
  const [loadingId, setLoadingId] = useState(null)
  const [search, setSearch] = useState("")

  // Sync local state with global tasks
  useEffect(() => {
    setLocalTasks(tasks)
  }, [tasks])


  // -----------------------------
  // Delete Task
  // -----------------------------
  const handleDelete = async (id) => {

    setLoadingId(id)

    const previousTasks = [...localTasks]

    const updatedTasks = localTasks.filter(task => task.id !== id)

    setLocalTasks(updatedTasks)

    try {

      const res = await deleteTask(id)

      if (res?.error) {
        throw new Error(res.message)
      }

      refreshTasks()

    } catch (error) {

      console.error("Delete failed", error)

      setLocalTasks(previousTasks)

    } finally {

      setLoadingId(null)

    }

  }


  // -----------------------------
  // Search Handler
  // -----------------------------
  const handleSearch = (e) => {

    const value = e.target.value

    setSearch(value)

    if (!value.trim()) {
      refreshTasks()
      return
    }

    searchTaskList(value)

  }


  // -----------------------------
  // Loading State
  // -----------------------------
  if (loading) {

    return (
      <div className="flex justify-center py-10">

        <p className="text-gray-400 animate-pulse">
          Loading tasks...
        </p>

      </div>
    )

  }

  return (

    <div className="flex flex-col gap-4 w-full">


      {/* Search + Filters */}

      <div className="flex flex-col md:flex-row gap-3">

        <input
          type="text"
          placeholder="Search tasks..."
          value={search}
          onChange={handleSearch}
          className="ai-input flex-1"
        />

        <div className="flex gap-2">

          <button
            onClick={refreshTasks}
            className="ai-btn"
          >
            All
          </button>

          <button
            onClick={loadCompletedTasks}
            className="ai-btn-secondary"
          >
            Completed
          </button>

          <button
            onClick={loadPendingTasks}
            className="ai-btn-secondary"
          >
            Pending
          </button>

        </div>

      </div>


      {/* Empty State */}

      {localTasks.length === 0 && (

        <div className="ai-card text-center">

          <p className="text-gray-400">
            No tasks found
          </p>

          <p className="text-sm text-gray-500 mt-2">
            Try saying "create task buy milk"
          </p>

        </div>

      )}


      {/* Task List */}

      {localTasks.map((task) => (

        <TaskItem
          key={task.id}
          task={task}
          onDelete={handleDelete}
          refreshTasks={refreshTasks}
          deleting={loadingId === task.id}
        />

      ))}

    </div>

  )

}