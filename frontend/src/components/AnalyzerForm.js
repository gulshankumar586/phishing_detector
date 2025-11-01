// frontend/src/components/AnalyzerForm.js
import React, { useState } from "react";

export default function AnalyzerForm({ onAnalyze, loading }) {
  const [url, setUrl] = useState("");

  const submit = (e) => {
    e.preventDefault();
    if (!url) return alert("Please enter a URL");
    onAnalyze(url);
  };

  return (
    <form onSubmit={submit} style={{ display: "flex", gap: 8, justifyContent: "center", marginBottom: 20 }}>
      <input
        type="text"
        placeholder="https://example.com"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
        style={{ flex: 1, padding: 10, fontSize: 16 }}
      />
      <button type="submit" disabled={loading} style={{ padding: "10px 16px", cursor: "pointer", border: "none", borderRadius: "4px", backgroundColor: "#13c060ff"}}>
        Analyze
      </button>
    </form>
  );
}
