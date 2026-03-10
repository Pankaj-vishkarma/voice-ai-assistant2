import { api } from "./api"

export const uploadVoice = async (audioBlob) => {

  try {

    const formData = new FormData()

    formData.append("audio", audioBlob)

    const response = await api.post(
      "/api/voice/upload",
      formData
    )

    const data = response.data

    return {
      transcript: data.transcript || "",
      intent: data.intent || "",
      response_text: data.response_text || "",
      audio_url: data.audio_url || "",
      tasks: data.tasks || [],
      error: false
    }

  } catch (error) {

    console.error("Voice Upload Error:", error)

    if (error.response) {
      return {
        error: true,
        message: error.response?.data?.error || "Server error",
        transcript: "",
        response_text: "",
        audio_url: ""
      }
    }

    return {
      error: true,
      message: "Network error. Backend may not be reachable.",
      transcript: "",
      response_text: "",
      audio_url: ""
    }
  }
}