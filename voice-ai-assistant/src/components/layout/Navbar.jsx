"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"

export default function Navbar() {

    const pathname = usePathname()

    const isActive = (path) => {

        if (path === "/") {
            return pathname === "/"
        }

        return pathname.startsWith(path)
    }

    const linkClass = (path) =>
        `font-medium transition ${isActive(path)
            ? "text-blue-400 border-b-2 border-blue-400 pb-1"
            : "text-gray-300 hover:text-blue-400"
        }`

    return (

        <nav className="navbar">

            <h1 className="text-blue-400 font-bold text-lg">
                Voice AI
            </h1>

            <div className="nav-links">

                <Link href="/" className={linkClass("/")}>
                    Home
                </Link>

                <Link href="/voice" className={linkClass("/voice")}>
                    Assistant
                </Link>

                <Link href="/tasks" className={linkClass("/tasks")}>
                    Tasks
                </Link>

            </div>

        </nav>

    )

}