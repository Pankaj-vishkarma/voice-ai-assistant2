"use client"

import Link from "next/link"
import { motion } from "framer-motion"

export default function Home() {

  return (

    <main className="container-ai">

      <section className="hero">

        <motion.h1
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          Voice AI Assistant
        </motion.h1>

        <p>
          A browser-based AI assistant that understands your voice,
          manages tasks, and responds with intelligent voice replies.
        </p>

        <div className="flex justify-center gap-4 mt-8">

          <Link href="/voice">

            <button className="ai-button">
              Start Assistant
            </button>

          </Link>

          <Link href="/tasks">

            <button className="ai-button ai-send">
              View Tasks
            </button>

          </Link>

        </div>

      </section>

    </main>

  )

}