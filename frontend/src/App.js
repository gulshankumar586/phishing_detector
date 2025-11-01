// frontend/src/App.js
import React, { useState } from "react";
import AnalyzerForm from "./components/AnalyzerForm";
import ResultCard from "./components/ResultCard";
import "./App.css";

function App() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyzeUrl = async (url) => {
    setLoading(true);
    setResult(null);
    try {
      const resp = await fetch("http://127.0.0.1:5000/api/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url }),
      });
      if (!resp.ok) {
        const err = await resp.json();
        throw new Error(err.detail || "Server error");
      }
      const data = await resp.json();
      setResult(data);
    } catch (err) {
      setResult({ error: err.message });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App" style={{ maxWidth: 900, margin: "40px auto", fontFamily: "Arial" }}>
    
      <h1 style={{ textAlign: "center" }}>🕵️ Phishing Detector</h1>
      <p style={{ textAlign: "center" }}>Enter a URL and the server will analyze it for phishing indicators.</p>

      <AnalyzerForm onAnalyze={analyzeUrl} loading={loading} />
      {loading && <p style={{ textAlign: "center" }}>Analyzing…</p>}
      {result && <ResultCard result={result} />}
    </div>
  );
}

export default App;
