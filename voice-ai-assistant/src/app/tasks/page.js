"use client"

import TaskList from "../../components/tasks/TaskList"
import { ListChecks } from "lucide-react"

export default function TasksPage() {

  return (

    <main className="container-ai flex flex-col gap-8">

      {/* Page Header */}

      <div className="
      ai-card
      text-center
      flex
      flex-col
      items-center
      gap-3
      ">

        <div className="flex items-center gap-2">

          <ListChecks
            size={22}
            className="text-blue-400"
          />

          <h1 className="
          text-2xl
          md:text-3xl
          font-bold
          bg-gradient-to-r
          from-blue-400
          to-cyan-300
          bg-clip-text
          text-transparent
          ">
            Task Manager
          </h1>

        </div>

        <p className="
        text-gray-400
        text-sm
        md:text-base
        max-w-xl
        ">
          Manage your tasks or create new ones using the voice assistant.
        </p>

      </div>


      {/* Task List Section */}

      <div className="
      ai-card
      flex
      flex-col
      gap-4
      ">

        <TaskList />

      </div>

    </main>

  )

}