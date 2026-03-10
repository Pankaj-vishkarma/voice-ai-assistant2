export const createAudioBlob = (chunks, mimeType) => {
  return new Blob(chunks, { type: mimeType })
}

export const playAudio = (url) => {
  const audio = new Audio(url)
  audio.play()
}

export const getAudioDuration = (blob) => {
  return new Promise((resolve) => {

    const audio = document.createElement("audio")

    audio.src = URL.createObjectURL(blob)

    audio.onloadedmetadata = () => {
      resolve(audio.duration)
    }
  })
}