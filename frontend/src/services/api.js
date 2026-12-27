const API_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000/api";

export async function sendMessage(question) {
  const response = await fetch(`${API_URL}/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ question }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Something went wrong");
  }

  return await response.json();
}