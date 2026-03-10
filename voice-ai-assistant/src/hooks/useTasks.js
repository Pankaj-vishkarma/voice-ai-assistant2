import { useState, useEffect, useCallback } from "react"
import {
  getTasks,
  searchTasks,
  getCompletedTasks,
  getPendingTasks
} from "../services/taskService"

export default function useTasks() {

  const [tasks, setTasks] = useState([])
  const [loading, setLoading] = useState(false)

  const [filter, setFilter] = useState("all")
  const [searchQuery, setSearchQuery] = useState("")


  // -----------------------------
  // Fetch All Tasks
  // -----------------------------
  const fetchTasks = useCallback(async () => {

    try {

      setLoading(true)

      const data = await getTasks()

      setTasks(data || [])

      setFilter("all")

    } catch (error) {

      console.error("Error fetching tasks", error)

    } finally {

      setLoading(false)

    }

  }, [])


  // -----------------------------
  // Search Tasks
  // -----------------------------
  const searchTaskList = useCallback(async (query) => {

    try {

      setLoading(true)

      const results = await searchTasks(query)

      setTasks(results || [])

      setSearchQuery(query)
      setFilter("search")

    } catch (error) {

      console.error("Search failed", error)

    } finally {

      setLoading(false)

    }

  }, [])


  // -----------------------------
  // Completed Tasks
  // -----------------------------
  const loadCompletedTasks = useCallback(async () => {

    try {

      setLoading(true)

      const results = await getCompletedTasks()

      setTasks(results || [])

      setFilter("completed")

    } catch (error) {

      console.error("Completed tasks error", error)

    } finally {

      setLoading(false)

    }

  }, [])


  // -----------------------------
  // Pending Tasks
  // -----------------------------
  const loadPendingTasks = useCallback(async () => {

    try {

      setLoading(true)

      const results = await getPendingTasks()

      setTasks(results || [])

      setFilter("pending")

    } catch (error) {

      console.error("Pending tasks error", error)

    } finally {

      setLoading(false)

    }

  }, [])


  // -----------------------------
  // Load tasks on mount
  // -----------------------------
  useEffect(() => {

    fetchTasks()

  }, [fetchTasks])


  return {

    tasks,
    loading,
    filter,
    searchQuery,

    refreshTasks: fetchTasks,
    searchTaskList,
    loadCompletedTasks,
    loadPendingTasks
  }

}