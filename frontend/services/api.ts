const API_BASE =
  "http://127.0.0.1:8000/api/v1";

export async function askQuestion(
  question: string
) {
  const response =
    await fetch(
      `${API_BASE}/ask`,
      {
        method: "POST",

        headers: {
          "Content-Type":
            "application/json",
        },

        body: JSON.stringify({
          question,
        }),
      }
    );

  return response.json();
}