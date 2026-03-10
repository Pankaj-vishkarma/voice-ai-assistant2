export const formatDate = (date) => {

  const d = new Date(date)

  return d.toLocaleDateString("en-IN", {
    year: "numeric",
    month: "short",
    day: "numeric"
  })
}

export const generateId = () => {
  return Math.random().toString(36).substring(2, 9)
}