"use client"

import { Mic } from "lucide-react"

export default function RecordingIndicator({ recording }) {

  if (!recording) return null

  return (

    <div className="flex items-center gap-3 text-red-400 font-medium">

      {/* Glowing Dot */}

      <span className="relative flex h-3 w-3">

        <span className="
        animate-ping
        absolute
        inline-flex
        h-full
        w-full
        rounded-full
        bg-red-500
        opacity-75
        "></span>

        <span className="
        relative
        inline-flex
        rounded-full
        h-3
        w-3
        bg-red-500
        "></span>

      </span>

      {/* Mic Icon */}

      <Mic size={18} />

      {/* Text */}

      <span className="tracking-wide">
        Recording...
      </span>

    </div>

  )

}