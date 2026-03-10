"use client"

import { useState, useRef, useEffect } from "react"
import { Mic, StopCircle, Send } from "lucide-react"

import useRecorder from "../../hooks/useRecorder"
import { uploadVoice } from "../../services/voiceService"

import RecordingIndicator from "./RecordingIndicator"
import Waveform from "./Waveform"
import useTasks from "../../hooks/useTasks"
import useVoiceStore from "../../store/voiceStore"

export default function VoiceRecorder() {

  const {
    status,
    audioBlob,
    startRecording,
    stopRecording,
    resetRecording
  } = useRecorder()

  const { refreshTasks } = useTasks()

  const {
    setTranscript,
    setResponseText,
    setAudioUrl,
    setProcessing,
    addHistory
  } = useVoiceStore()

  const [responseTextLocal, setResponseTextLocal] = useState("")
  const [audioUrlLocal, setAudioUrlLocal] = useState("")
  const [loading, setLoading] = useState(false)

  const audioRef = useRef(null)

  const API_BASE =
    process.env.NEXT_PUBLIC_API_URL || "http://localhost:5000"

  // -----------------------------
  // Upload Voice
  // -----------------------------
  const handleUpload = async () => {

    if (!audioBlob || loading) return

    setLoading(true)
    setProcessing(true)

    try {

      const res = await uploadVoice(audioBlob)

      if (res?.error) {

        setResponseTextLocal(res.message || "Voice command failed")
        setProcessing(false)

        return
      }

      // Transcript
      if (res.transcript) {
        setTranscript(res.transcript)
      }

      // Response text
      const aiResponse = res.response_text || ""

      setResponseText(aiResponse)
      setResponseTextLocal(aiResponse)

      // 🆕 Save conversation history
      if (res.transcript && aiResponse) {
        addHistory(res.transcript, aiResponse)
      }

      // Refresh tasks if task action
      if (
        res.intent === "create_task" ||
        res.intent === "delete_task" ||
        res.intent === "update_task" ||
        res.intent === "complete_task"
      ) {
        refreshTasks()
      }

      // Handle TTS Audio
      if (res.audio_url) {

        const fullUrl = `${API_BASE}${res.audio_url}`

        setAudioUrl(fullUrl)
        setAudioUrlLocal(fullUrl)

        if (audioRef.current) {
          audioRef.current.pause()
          audioRef.current = null
        }

        const audio = new Audio(fullUrl)
        audio.preload = "auto"

        audio.oncanplaythrough = () => {
          audio.play().catch(() => { })
        }

        audioRef.current = audio
      }

      resetRecording()

    } catch (err) {

      console.error(err)

      setResponseTextLocal("Voice command processing failed")

    } finally {

      setProcessing(false)
      setLoading(false)

    }

  }

  // -----------------------------
  // Cleanup
  // -----------------------------
  useEffect(() => {

    return () => {

      if (audioRef.current) {
        audioRef.current.pause()
      }

    }

  }, [])


  return (

    <div className="flex flex-col gap-6 items-center w-full">

      {/* Recording Indicator */}

      <RecordingIndicator recording={status === "recording"} />

      {/* Waveform */}

      <Waveform recording={status === "recording"} />

      {/* Buttons */}

      <div className="flex flex-wrap justify-center gap-3 w-full">

        <button
          onClick={() => {

            setResponseTextLocal("")
            setAudioUrlLocal("")

            startRecording()

          }}
          disabled={status === "recording" || loading}
          className="ai-button flex items-center justify-center gap-2 w-full sm:w-auto"
        >
          <Mic size={18} />
          Start
        </button>

        <button
          onClick={stopRecording}
          disabled={status !== "recording"}
          className="ai-button ai-stop flex items-center justify-center gap-2 w-full sm:w-auto"
        >
          <StopCircle size={18} />
          Stop
        </button>

        <button
          onClick={handleUpload}
          disabled={!audioBlob || loading}
          className="ai-button ai-send flex items-center justify-center gap-2 w-full sm:w-auto"
        >
          <Send size={18} />
          {loading ? "Processing..." : "Send"}
        </button>

      </div>


      {/* Loading Message */}

      {loading && (

        <p className="text-gray-400 text-sm animate-pulse text-center">

          AI is processing your voice command...

        </p>

      )}


      {/* AI Response */}

      {responseTextLocal && (

        <div className="ai-card w-full mt-4">

          <p className="font-semibold mb-2">
            AI Response
          </p>

          <p className="text-gray-200 leading-relaxed">
            {responseTextLocal}
          </p>

          {audioUrlLocal && (

            <audio
              controls
              src={audioUrlLocal}
              className="mt-3 w-full"
            />

          )}

        </div>

      )}

    </div>

  )

}