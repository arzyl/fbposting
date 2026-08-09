"use client";

import {useState} from "react";

export default function Page() {
  const [text, setText] = useState("");
  const [loading, setLoading] = useState(false);

  const generateVideo = async () => {
    if (!text) {
      alert("Please enter a verse");
      return;
    }

    setLoading(true);

    try {
      const res = await fetch("/api/render", {
        method: "POST",
        body: JSON.stringify({text}),
      });

      const data = await res.json();

      if (data.url) {
        window.open(data.url, "_blank");
      } else {
        alert("Failed to generate video");
      }
    } catch (err) {
      console.error(err);
      alert("Error generating video");
    }

    setLoading(false);
  };

  return (
    <div style={{padding: 20, maxWidth: 600, margin: "0 auto"}}>
      <h1>Verse Video Generator</h1>

      <textarea
        placeholder="Type your verse here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        rows={6}
        style={{
          width: "100%",
          padding: 10,
          fontSize: 16,
          marginBottom: 20,
        }}
      />

      <button
        onClick={generateVideo}
        style={{
          padding: "12px 20px",
          fontSize: 16,
          cursor: "pointer",
          width: "100%",
        }}
      >
        {loading ? "Generating..." : "Generate Video"}
      </button>
    </div>
  );
}