import { create } from "zustand"

const useVoiceStore = create((set) => ({

  transcript: "",
  responseText: "",
  audioUrl: "",
  processing: false,

  // Conversation history
  history: [],


  // -----------------------------
  // Set Transcript
  // -----------------------------
  setTranscript: (text) =>
    set({
      transcript: text
    }),


  // -----------------------------
  // Set AI Response
  // -----------------------------
  setResponseText: (text) =>
    set({
      responseText: text
    }),


  // -----------------------------
  // Set Audio URL
  // -----------------------------
  setAudioUrl: (url) =>
    set({
      audioUrl: url
    }),


  // -----------------------------
  // Processing State
  // -----------------------------
  setProcessing: (value) =>
    set({
      processing: value
    }),


  // -----------------------------
  // Add Conversation History
  // -----------------------------
  addHistory: (user, ai) =>
    set((state) => {

      // avoid empty history
      if (!user || !ai) return state

      return {
        history: [...state.history, { user, ai }]
      }

    }),


  // -----------------------------
  // Clear Conversation History
  // -----------------------------
  clearHistory: () =>
    set({
      history: []
    }),


  // -----------------------------
  // Reset Voice State
  // -----------------------------
  resetVoice: () =>
    set({
      transcript: "",
      responseText: "",
      audioUrl: "",
      processing: false
    })

}))

export default useVoiceStore