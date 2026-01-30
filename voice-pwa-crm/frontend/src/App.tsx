import { useEffect, useRef, useState } from "react";
import { extractFromTranscript } from "./api";

declare global {
  interface Window {
    webkitSpeechRecognition: any;
    SpeechRecognition: any;
  }
}

export default function App() {
  const recognitionRef = useRef<any>(null);

  const [listening, setListening] = useState(false);
  const [transcript, setTranscript] = useState("");
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const SpeechRecognition =
      window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
      setError("Speech recognition not supported in this browser");
      return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = "en-IN";
    recognition.continuous = true;
    recognition.interimResults = true;

    recognition.onresult = (event: any) => {
      let text = "";
      for (let i = event.resultIndex; i < event.results.length; i++) {
        text += event.results[i][0].transcript;
      }
      setTranscript(text.trim());
    };

    recognition.onerror = (e: any) => {
      setError(e.error);
    };

    recognitionRef.current = recognition;
  }, []);

  const startRecording = () => {
    setTranscript("");
    setResult(null);
    setError(null);
    recognitionRef.current.start();
    setListening(true);
  };

  const stopRecording = () => {
    recognitionRef.current.stop();
    setListening(false);
  };

  const submitTranscript = async () => {
    try {
      setLoading(true);
      const data = await extractFromTranscript(transcript);
      setResult(data);
    } catch (e: any) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: 20, maxWidth: 700, margin: "auto" }}>
      <h2>🎙 Voice CRM Assistant</h2>

      <button onClick={listening ? stopRecording : startRecording}>
        {listening ? "Stop Recording" : "Start Recording"}
      </button>

      <h3>Live Transcription</h3>
      <textarea
        value={transcript}
        rows={6}
        style={{ width: "100%" }}
        readOnly
      />

      <button
        onClick={submitTranscript}
        disabled={!transcript || loading}
        style={{ marginTop: 10 }}
      >
        {loading ? "Processing..." : "Send to Extract API"}
      </button>

      {error && <p style={{ color: "red" }}>{error}</p>}

      {result && (
        <>
          <h3>Extracted JSON</h3>
          <pre
            style={{
              background: "#0f172a",
              color: "#e5e7eb",
              padding: 12,
              overflowX: "auto"
            }}
          >
            {JSON.stringify(result, null, 2)}
          </pre>
        </>
      )}
    </div>
  );
}
