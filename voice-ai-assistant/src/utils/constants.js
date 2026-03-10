export const AUDIO_CONFIG = {

  mimeType:
    typeof window !== "undefined" &&
    typeof window.MediaRecorder !== "undefined" &&
    window.MediaRecorder.isTypeSupported &&
    window.MediaRecorder.isTypeSupported("audio/webm")
      ? "audio/webm"
      : "audio/webm;codecs=opus",

  audioBitsPerSecond: 128000

}

export const RECORDING_STATUS = {

  IDLE: "idle",

  RECORDING: "recording",

  STOPPED: "stopped"

}