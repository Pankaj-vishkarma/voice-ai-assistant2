import axios from "axios"

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:5000"

export const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 60000
})

/* Response interceptor */
api.interceptors.response.use(
  (response) => response,

  (error) => {

    if (error.response) {
      console.error("API Error:", error.response.data)

      return Promise.reject({
        message: error.response.data?.error || "Server error",
        status: error.response.status
      })
    }

    if (error.request) {
      console.error("Network Error:", error.request)

      return Promise.reject({
        message: "Network error. Backend may be offline."
      })
    }

    console.error("Unexpected Error:", error.message)

    return Promise.reject({
      message: error.message
    })
  }
)