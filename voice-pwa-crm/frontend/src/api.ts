export async function extractFromTranscript(transcript: string) {
  const res = await fetch("http://127.0.0.1:8000/extract", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ transcript })
  });

  if (!res.ok) {
    throw new Error("Failed to extract data");
  }

  return res.json();
}
