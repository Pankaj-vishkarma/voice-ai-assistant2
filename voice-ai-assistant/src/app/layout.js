import { Geist, Geist_Mono } from "next/font/google"
import "./globals.css"

import Navbar from "../components/layout/Navbar"
import Footer from "../components/layout/Footer"

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
})

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
})

export const metadata = {
  title: "Voice AI Assistant",
  description: "AI powered voice assistant for task management",
}

export default function RootLayout({ children }) {

  return (

    <html lang="en">

      <body
        className={`
        ${geistSans.variable}
        ${geistMono.variable}
        antialiased
        min-h-screen
        flex
        flex-col
        bg-gradient-to-b
        from-slate-900
        via-slate-950
        to-black
        text-gray-200
        `}
      >

        {/* Navbar */}

        <Navbar />

        {/* Main Content */}

        <main className="flex-1 w-full flex justify-center px-4">

          <div className="w-full max-w-6xl">

            {children}

          </div>

        </main>

        {/* Footer */}

        <Footer />

      </body>

    </html>

  )

}