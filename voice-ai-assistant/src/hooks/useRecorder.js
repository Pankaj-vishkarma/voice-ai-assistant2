import { useState, useRef, useEffect } from "react"
import { AUDIO_CONFIG, RECORDING_STATUS } from "../utils/constants"

export default function useRecorder() {

  const [status, setStatus] = useState(RECORDING_STATUS.IDLE)
  const [audioBlob, setAudioBlob] = useState(null)

  const mediaRecorderRef = useRef(null)
  const chunksRef = useRef([])
  const streamRef = useRef(null)

  const startRecording = async () => {

    try {

      if (
        !navigator.mediaDevices ||
        !navigator.mediaDevices.getUserMedia ||
        typeof MediaRecorder === "undefined"
      ) {
        alert("Audio recording not supported in this browser")
        return
      }

      const stream = await navigator.mediaDevices.getUserMedia({
        audio: {
          echoCancellation: true,
          noiseSuppression: true,
          autoGainControl: true,
          sampleRate: 44100
        }
      })

      streamRef.current = stream

      const options = {}

      if (AUDIO_CONFIG.mimeType) {
        options.mimeType = AUDIO_CONFIG.mimeType
      }

      const mediaRecorder = new MediaRecorder(stream, options)

      mediaRecorderRef.current = mediaRecorder

      chunksRef.current = []

      mediaRecorder.ondataavailable = (event) => {
        if (event.data && event.data.size > 0) {
          chunksRef.current.push(event.data)
        }
      }

      mediaRecorder.onstop = () => {

        if (!chunksRef.current.length) {
          console.warn("No audio chunks recorded")
          return
        }

        const blob = new Blob(chunksRef.current, {
          type: AUDIO_CONFIG.mimeType || "audio/webm"
        })

        console.log("Audio blob created:", blob)

        setAudioBlob(blob)

        chunksRef.current = []

        if (streamRef.current) {
          streamRef.current.getTracks().forEach(track => track.stop())
          streamRef.current = null
        }
      }

      mediaRecorder.onerror = (event) => {
        console.error("MediaRecorder error:", event.error)
      }

      mediaRecorder.start(250)

      setStatus(RECORDING_STATUS.RECORDING)

    } catch (error) {

      console.error("Microphone Error:", error)

      alert("Microphone access denied or unavailable")
    }
  }

  const stopRecording = () => {

    if (
      mediaRecorderRef.current &&
      status === RECORDING_STATUS.RECORDING
    ) {

      if (mediaRecorderRef.current.state !== "inactive") {
        mediaRecorderRef.current.stop()
      }

      setStatus(RECORDING_STATUS.STOPPED)
    }
  }

  const resetRecording = () => {

    setAudioBlob(null)

    setStatus(RECORDING_STATUS.IDLE)

    chunksRef.current = []

    if (streamRef.current) {
      streamRef.current.getTracks().forEach(track => track.stop())
      streamRef.current = null
    }
  }

  useEffect(() => {

    return () => {

      if (mediaRecorderRef.current) {
        try {
          if (mediaRecorderRef.current.state !== "inactive") {
            mediaRecorderRef.current.stop()
          }
        } catch (e) {
          console.warn("Recorder cleanup error:", e)
        }
      }

      if (streamRef.current) {
        streamRef.current.getTracks().forEach(track => track.stop())
      }

    }

  }, [])

  return {
    status,
    audioBlob,
    startRecording,
    stopRecording,
    resetRecording
  }
}