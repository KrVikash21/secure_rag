import { useState } from "react";

export function Recorder({ onResult }: { onResult: (t: string) => void }) {
  const [listening, setListening] = useState(false);
  const recognition =
    new (window as any).webkitSpeechRecognition() ||
    new (window as any).SpeechRecognition();

  recognition.lang = "en-IN";
  recognition.continuous = true;

  recognition.onresult = (e: any) => {
    const text = Array.from(e.results)
      .map((r: any) => r[0].transcript)
      .join(" ");
    onResult(text);
  };

  return (
    <button
      onClick={() => {
        listening ? recognition.stop() : recognition.start();
        setListening(!listening);
      }}
    >
      {listening ? "Stop Recording" : "Start Recording"}
    </button>
  );
}
