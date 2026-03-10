"use client"

import { useState } from "react"
import { Pencil, Trash2, Check } from "lucide-react"

import { updateTask, completeTask } from "../../services/taskService"

export default function TaskItem({
  task,
  onDelete,
  refreshTasks,
  deleting
}) {

  const [editing, setEditing] = useState(false)
  const [taskText, setTaskText] = useState(task.task)
  const [loading, setLoading] = useState(false)
  const [completeLoading, setCompleteLoading] = useState(false)

  const handleUpdate = async () => {

    if (!taskText.trim()) return

    try {

      setLoading(true)

      await updateTask(task.id, taskText)

      setEditing(false)

      refreshTasks()

    } catch (error) {

      console.error("Update failed", error)

    } finally {

      setLoading(false)

    }

  }

  const handleComplete = async () => {

    try {

      setCompleteLoading(true)

      await completeTask(task.id)

      refreshTasks()

    } catch (error) {

      console.error("Complete task failed", error)

    } finally {

      setCompleteLoading(false)

    }

  }

  return (

    <div className="task-card flex flex-col sm:flex-row sm:items-center gap-3 group">

      {/* Task Content */}

      <div className="flex items-center gap-3 flex-1">

        <input
          type="checkbox"
          checked={task.completed === 1}
          onChange={handleComplete}
          disabled={completeLoading}
          className="w-5 h-5 accent-blue-500 cursor-pointer"
        />

        {editing ? (

          <input
            value={taskText}
            onChange={(e) => setTaskText(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") handleUpdate()
            }}
            className="
            flex-1
            ai-input
            text-sm
            "
          />

        ) : (

          <span
            className={`flex-1 text-sm transition-all duration-200
            ${task.completed === 1
                ? "line-through text-gray-400"
                : "text-gray-200"
              }
            `}
          >
            {task.task}
          </span>

        )}

      </div>


      {/* Action Buttons */}

      <div className="flex flex-wrap gap-2 justify-end">

        {editing ? (

          <>
            <button
              onClick={handleUpdate}
              disabled={loading}
              className="
              task-btn
              bg-green-600
              hover:bg-green-700
              flex items-center gap-1
              text-sm
              "
            >
              <Check size={16} />

              {loading ? "Saving..." : "Save"}

            </button>

            <button
              onClick={() => {
                setEditing(false)
                setTaskText(task.task)
              }}
              className="
              task-btn
              bg-gray-600
              hover:bg-gray-700
              text-sm
              "
            >
              Cancel
            </button>
          </>

        ) : (

          <>

            <button
              onClick={() => setEditing(true)}
              className="
              task-btn
              task-edit
              hover:scale-105
              flex items-center gap-1
              text-sm
              "
            >
              <Pencil size={16} />
              Edit
            </button>

            <button
              onClick={() => onDelete(task.id)}
              disabled={deleting}
              className="
              task-btn
              task-delete
              hover:scale-105
              flex items-center gap-1
              text-sm
              "
            >
              <Trash2 size={16} />

              {deleting ? "Deleting..." : "Delete"}

            </button>

          </>

        )}

      </div>

    </div>

  )

}