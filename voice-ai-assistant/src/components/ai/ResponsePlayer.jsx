"use client"

import { Sparkles, Volume2 } from "lucide-react"
import useVoiceStore from "../../store/voiceStore"

export default function ResponsePlayer() {

  const { responseText, audioUrl } = useVoiceStore()

  return (

    <div className="ai-card flex flex-col gap-4">

      {/* Header */}

      <div className="flex items-center gap-2">

        <Sparkles size={18} className="text-blue-400" />

        <h3 className="text-lg font-semibold bg-gradient-to-r from-blue-400 to-indigo-400 bg-clip-text text-transparent">
          AI Response
        </h3>

      </div>


      {/* Response Text */}

      {responseText ? (

        <p className="text-gray-200 leading-relaxed text-sm md:text-base">
          {responseText}
        </p>

      ) : (

        <p className="text-gray-400 italic text-sm">
          AI response will appear here after processing your voice command.
        </p>

      )}


      {/* Audio Player */}

      {audioUrl && (

        <div className="flex items-center gap-2">

          <Volume2 size={18} className="text-indigo-400" />

          <audio
            controls
            autoPlay
            src={audioUrl}
            className="w-full rounded-lg"
          />

        </div>

      )}

    </div>

  )

}