import React from 'react';
import { createRoot } from 'react-dom/client';
import './index.css';
import App from './App';
import reportWebVitals from './reportWebVitals'; // Moved to top ✅

// Optional global styles (commented out for now)
// import './styles/global.css'; // Uncomment later when you create it

const container = document.getElementById('root');
const root = createRoot(container);

root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);

// Optional: measure app performance
reportWebVitals(console.log);
