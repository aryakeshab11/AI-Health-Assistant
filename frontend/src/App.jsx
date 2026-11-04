 :root {
  --bg-start: #f0fdf4;
  --bg-end: #ecfeff;
  --panel-bg: rgba(255, 255, 255, 0.9);
  --panel-border: rgba(15, 23, 42, 0.08);
  --panel-shadow: rgba(15, 23, 42, 0.08);
  --text: #0f172a;
  --muted: #475569;
  --field-bg: #ffffff;
  --field-border: #cbd5e1;
  --field-text: #0f172a;
  --segment-bg: #eef2ff;
  --segment-text: #1f2937;
  --segment-active-bg: #2d6cdf;
  --segment-active-text: #ffffff;
  --button-bg-start: #22c55e;
  --button-bg-end: #0ea5e9;
  --button-text: #ffffff;
  --reply-bg: #f8fafc;
  --reply-border: #e2e8f0;
  --safety-bg: #fff1f2;
  --safety-text: #991b1b;
}

:root[data-theme='dark'] {
  --bg-start: #020817;
  --bg-end: #0f172a;
  --panel-bg: rgba(15, 23, 42, 0.9);
  --panel-border: rgba(148, 163, 184, 0.2);
  --panel-shadow: rgba(2, 6, 23, 0.6);
  --text: #e2e8f0;
  --muted: #cbd5e1;
  --field-bg: #0f172a;
  --field-border: #334155;
  --field-text: #e2e8f0;
  --segment-bg: #1e293b;
  --segment-text: #e2e8f0;
  --segment-active-bg: #3b82f6;
  --segment-active-text: #ffffff;
  --button-bg-start: #16a34a;
  --button-bg-end: #0284c7;
  --button-text: #ffffff;
  --reply-bg: #0f172a;
  --reply-border: rgba(148, 163, 184, 0.2);
  --safety-bg: rgba(127, 29, 29, 0.25);
  --safety-text: #fecaca;
}

body {
  margin: 0;
  font-family: Inter, Arial, sans-serif;
  background: linear-gradient(135deg, var(--bg-start), var(--bg-end));
  color: var(--text);
  transition: background 0.2s ease, color 0.2s ease;
}

* {
  box-sizing: border-box;
}

button,
input,
textarea,
select {
  font: inherit;
}

.app-shell {
  min-height: 100vh;
  display: grid;
  place-items: center;
  padding: 24px;
}

.panel {
  width: min(760px, 100%);
  background: var(--panel-bg);
  border: 1px solid var(--panel-border);
  border-radius: 20px;
  padding: 28px;
  box-shadow: 0 12px 28px var(--panel-shadow);
  transition: background 0.2s ease, border-color 0.2s ease;
}

.header-row {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  align-items: flex-start;
  margin-bottom: 8px;
}

h1 {
  margin: 0 0 8px;
  font-size: clamp(2rem, 2vw + 1rem, 3rem);
}

.subtitle {
  margin: 0 0 20px;
  color: var(--muted);
}

label {
  display: block;
  margin-top: 16px;
  margin-bottom: 8px;
  font-weight: 600;
}

input,
textarea,
select {
  width: 100%;
  padding: 12px 14px;
  border-radius: 12px;
  border: 1px solid var(--field-border);
  background: var(--field-bg);
  color: var(--field-text);
}

textarea {
  resize: vertical;
  min-height: 140px;
}

button {
  margin-top: 18px;
  width: 100%;
  padding: 12px 16px;
  border: none;
  border-radius: 12px;
  background: linear-gradient(135deg, var(--button-bg-start), var(--button-bg-end));
  color: var(--button-text);
  font-weight: 700;
  cursor: pointer;
}

button:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.segment,
.agent-button {
  width: auto;
  margin-top: 0;
  background: var(--segment-bg);
  color: var(--segment-text);
  border: 1px solid transparent;
}

.segment.active {
  background: var(--segment-active-bg);
  color: var(--segment-active-text);
}

.theme-picker {
  min-width: 180px;
  margin-top: 8px;
}

.theme-picker label {
  margin-top: 0;
  margin-bottom: 6px;
}

.reply-box {
  margin-top: 24px;
  padding: 18px;
  border-radius: 16px;
  background: var(--reply-bg);
  border: 1px solid var(--reply-border);
}

.reply-box h2 {
  margin-top: 0;
}

.safety-box {
  background: var(--safety-bg);
  color: var(--safety-text);
  border: 1px solid rgba(153, 27, 27, 0.2);
}

@media (max-width: 640px) {
  .header-row {
    flex-direction: column;
  }

  .theme-picker {
    width: 100%;
  }
}

