// // frontend/src/components/ResultCard.js
// import React from "react";

// export default function ResultCard({ result }) {
//   if (result.error) {
//     return (
//       <div style={{ border: "1px solid #f5c6cb", padding: 16, background: "#f8d7da" }}>
//         Error: {result.error}
//       </div>
//     );
//   }

//   const analysis = result.url_analysis || {};
//   const findings = analysis.findings || [];
//   const status = analysis.status || "Unknown";

//   return (
//     <div style={{ border: "1px solid #ddd", padding: 16, borderRadius: 6 }}>
//       <h3>Analysis Result</h3>
//       <p><strong>URL:</strong> {result.url_checked}</p>
//       <p>
//         <strong>Status:</strong>{" "}
//         <span
//           style={{
//             color: status === "Phishing" ? "red" : status === "Suspicious" ? "orange" : "green",
//             fontWeight: "bold"
//           }}
//         >
//           {status.toUpperCase()}
//         </span>{" "}
//         ({analysis.score || 0})
//       </p>
//       <p><strong>Analyzed at:</strong> {new Date(result.timestamp).toLocaleString()}</p>

//       <h4>Findings</h4>
//       {findings.length > 0 ? (
//         <ul>
//           {findings.map((f, i) => (
//             <li key={i}>{f}</li>
//           ))}
//         </ul>
//       ) : (
//         <p style={{ color: "gray" }}>No findings reported.</p>
//       )}

//       <div style={{ marginTop: 12 }}>
//         <a href={`https://www.google.com/s2/favicons?domain=${result.url_checked}`} target="_blank" rel="noreferrer">
//           View favicon
//         </a>
//         &nbsp;|&nbsp;
//         { <a
//           href={`data:text/plain;charset=utf-8,${encodeURIComponent(JSON.stringify(result, null, 2))}`}
//           download="phishing_report.json"
//         >
//           Download report
//         </a>}
//       </div>
//     </div>
//   );
// }

// frontend/src/components/ResultCard.js
import React from "react";

export default function ResultCard({ result }) {
  if (result.error) {
    return (
      <div style={{ border: "1px solid #f5c6cb", padding: 16, background:   "#f8d7da" }}>
        Error: {result.error}
      </div>
    );
  }

  const analysis = result.url_analysis || {};
  const findings = analysis.findings || [];
  const status = analysis.status || "Unknown";

  return (
    <div style={{ border: "1px solid #ddd", padding: 16, borderRadius: 6 }}>
      <h3>Analysis Result</h3>
      <p><strong>URL:</strong> {result.url_checked}</p>
      <p>
        <strong>Status:</strong>{" "}
        <span
          style={{
            color: status === "Phishing" ? "red" : status === "Suspicious" ? "orange" : "green",
            fontWeight: "bold"
          }}
        >
          {status.toUpperCase()}
        </span>{" "}
        ({analysis.score || 0})
      </p>
      <p><strong>Analyzed at:</strong> {new Date(result.timestamp).toLocaleString()}</p>

      <h4>Findings</h4>
      {findings.length > 0 ? (
        <ul>
          {findings.map((f, i) => (
            <li key={i}>{f}</li>
          ))}
        </ul>
      ) : (
        <p style={{ color: "gray" }}>No findings reported.</p>
      )}

      <div style={{ marginTop: 12 }}>
        <a
          href={`data:text/plain;charset=utf-8,${encodeURIComponent(JSON.stringify(result, null, 2))}`}
          download="phishing_report.json"
        >
          Download report
        </a>
      </div>
    </div>
  );
}

