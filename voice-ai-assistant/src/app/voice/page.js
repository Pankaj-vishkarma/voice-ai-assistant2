"use client"

import { Mic, MessageSquare, Sparkles, History } from "lucide-react"

import VoiceRecorder from "../../components/voice/VoiceRecorder"
import TranscriptView from "../../components/ai/TranscriptView"
import ResponsePlayer from "../../components/ai/ResponsePlayer"
import ChatHistory from "../../components/ai/ChatHistory"

export default function VoicePage() {

  return (

    <main className="container-ai flex flex-col gap-8">

      {/* Assistant Header */}

      <div className="ai-card text-center flex flex-col items-center gap-2">

        <div className="flex items-center gap-2">

          <Sparkles size={20} className="text-blue-400" />

          <h1 className="text-2xl md:text-3xl font-bold">
            Talk to your AI Assistant
          </h1>

        </div>

        <p className="text-gray-400 text-sm md:text-base max-w-xl">
          Click start and give a voice command to manage your tasks.
        </p>

      </div>


      {/* Voice Control */}

      <div className="ai-card text-center flex flex-col gap-4">

        <div className="flex items-center justify-center gap-2">

          <Mic size={18} className="text-blue-400" />

          <h2 className="text-lg font-semibold">
            Voice Control
          </h2>

        </div>

        <VoiceRecorder />

      </div>


      {/* Conversation History */}

      <div className="ai-card flex flex-col gap-2">

        <div className="flex items-center gap-2">

          <History size={18} className="text-indigo-400" />

          <h2 className="font-semibold">
            Conversation
          </h2>

        </div>

        <ChatHistory />

      </div>


      {/* Transcript Panel */}

      <div className="ai-card flex flex-col gap-2">

        <div className="flex items-center gap-2">

          <MessageSquare size={18} className="text-indigo-400" />

          <h2 className="font-semibold">
            Transcript
          </h2>

        </div>

        <TranscriptView />

      </div>


      {/* AI Response Panel */}

      <div className="ai-card flex flex-col gap-2">

        <div className="flex items-center gap-2">

          <Sparkles size={18} className="text-indigo-400" />

          <h2 className="font-semibold">
            AI Response
          </h2>

        </div>

        <ResponsePlayer />

      </div>

    </main>

  )

}