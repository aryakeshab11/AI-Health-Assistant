import { useEffect, useMemo, useState } from 'react'
import {
  getClientTimezone,
  getCurrentTimeForUser,
  getGreetingForUser,
} from './timezone'

const STORAGE_KEY = 'ai-health-coach-profile'
const THEME_KEY = 'ai-health-coach-theme'
const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000').replace(/\/$/, '')

const HEALTH_OPTIONS = [
  { value: 'general_wellness', label: 'General wellness' },
  { value: 'diabetes', label: 'Diabetes' },
  { value: 'heart_health', label: 'Heart health' },
  { value: 'cancer_support', label: 'Cancer support' },
]

const THEME_OPTIONS = [
  { value: 'system', label: 'System default' },
  { value: 'light', label: 'Light' },
  { value: 'dark', label: 'Dark' },
]

function App() {
  const [message, setMessage] = useState('')
  const [goals, setGoals] = useState('sleep, hydration')
  const [reply, setReply] = useState('')
  const [loading, setLoading] = useState(false)
  const [healthFocus, setHealthFocus] = useState('general_wellness')
  const [userTimezone, setUserTimezone] = useState(() => getClientTimezone())
  const [accessToken, setAccessToken] = useState('')
  const [apiStatus, setApiStatus] = useState('unknown')
  const [theme, setTheme] = useState(() => window.localStorage.getItem(THEME_KEY) || 'system')

  useEffect(() => {
    const savedProfile = window.localStorage.getItem(STORAGE_KEY)
    if (!savedProfile) return
    try {
      const parsed = JSON.parse(savedProfile)
      if (parsed.healthFocus) setHealthFocus(parsed.healthFocus)
      if (parsed.timezone) setUserTimezone(parsed.timezone)
    } catch {
      window.localStorage.removeItem(STORAGE_KEY)
    }
  }, [])

  useEffect(() => {
    const applyTheme = () => {
      const dark = theme === 'dark' || (
        theme === 'system' && window.matchMedia('(prefers-color-scheme: dark)').matches
      )
      document.documentElement.setAttribute('data-theme', dark ? 'dark' : 'light')
    }
    applyTheme()
    window.localStorage.setItem(THEME_KEY, theme)
    const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)')
    mediaQuery.addEventListener('change', applyTheme)
    return () => mediaQuery.removeEventListener('change', applyTheme)
  }, [theme])

  useEffect(() => {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify({ healthFocus, timezone: userTimezone }))
  }, [healthFocus, userTimezone])

  const goalList = useMemo(
    () => goals.split(',').map((goal) => goal.trim()).filter(Boolean),
    [goals],
  )
  const greeting = getGreetingForUser(userTimezone)
  const currentLocalTime = getCurrentTimeForUser(userTimezone)

  const checkApi = async () => {
    setApiStatus('checking')
    try {
      const response = await fetch(`${API_BASE_URL}/health`, { signal: AbortSignal.timeout(8000) })
      if (!response.ok) throw new Error(`HTTP ${response.status}`)
      setApiStatus('connected')
      setReply('Backend is reachable.')
    } catch (error) {
      setApiStatus('offline')
      setReply(`Could not reach backend at ${API_BASE_URL}. Check that FastAPI is running and VITE_API_BASE_URL is correct. ${error.message}`)
    }
  }

  const sendMessage = async () => {
    if (!message.trim()) {
      setReply('Enter a message first.')
      return
    }
    if (!accessToken.trim()) {
      setReply('Authentication required. Enter a valid API bearer token. For local-only development, start the backend with AUTH_DISABLED=true.')
      return
    }

    setLoading(true)
    setReply('')
    try {
      const response = await fetch(`${API_BASE_URL}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${accessToken.trim()}`,
        },
        body: JSON.stringify({
          message: message.trim(),
          goals: goalList,
          context: { source: 'webapp', health_focus: healthFocus, timezone: userTimezone },
        }),
        signal: AbortSignal.timeout(60000),
      })

      const data = await response.json().catch(() => ({}))
      if (!response.ok) {
        if (response.status === 401) throw new Error('Authentication failed (401). Check the bearer token.')
        if (response.status === 503) throw new Error(data.detail || 'Backend authentication or service is not configured (503).')
        throw new Error(data.detail || `Backend returned HTTP ${response.status}.`)
      }
      setReply(data.reply || 'The backend returned an empty reply.')
    } catch (error) {
      if (error.name === 'TimeoutError') {
        setReply('The request timed out. Check that the backend and LLM service are responsive.')
      } else if (error instanceof TypeError) {
        setReply(`Could not connect to ${API_BASE_URL}. Confirm FastAPI is running, the API URL is correct, and CORS allows this frontend origin.`)
      } else {
        setReply(error.message || 'The request failed.')
      }
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-shell">
      <div className="panel">
        <div className="header-row">
          <div>
            <h1>AI Health Coach</h1>
            <p className="subtitle">{greeting} — {currentLocalTime}</p>
            <p className="subtitle" style={{ marginTop: 4 }}>Local timezone: {userTimezone}</p>
          </div>
          <div className="theme-picker">
            <label htmlFor="theme-select">Theme</label>
            <select id="theme-select" value={theme} onChange={(event) => setTheme(event.target.value)}>
              {THEME_OPTIONS.map((option) => <option key={option.value} value={option.value}>{option.label}</option>)}
            </select>
          </div>
        </div>

        <section className="auth-card" aria-labelledby="access-heading">
          <h2 id="access-heading">API access</h2>
          <label htmlFor="api-token">Bearer token</label>
          <input
            id="api-token"
            type="password"
            autoComplete="off"
            value={accessToken}
            onChange={(event) => setAccessToken(event.target.value)}
            placeholder="Paste a valid API access token"
          />
          <button type="button" className="secondary-button" onClick={() => setAccessToken('')}>
            Clear token
          </button>
          <p className="tiny-text">Token remains in memory only and is cleared when you reload this page. Do not use this manual token field as a production sign-in flow.</p>
        </section>

        <section className="onboarding-card" style={{ marginBottom: 16 }}>
          <h2 style={{ marginBottom: 8 }}>Choose a guidance focus</h2>
          <label htmlFor="health-focus">Focus (sent as context; it does not select a clinical specialist)</label>
          <select id="health-focus" value={healthFocus} onChange={(event) => setHealthFocus(event.target.value)}>
            {HEALTH_OPTIONS.map((option) => <option key={option.value} value={option.value}>{option.label}</option>)}
          </select>
        </section>

        <label htmlFor="goals">Goals</label>
        <input id="goals" value={goals} onChange={(event) => setGoals(event.target.value)} placeholder="sleep, hydration, exercise" />

        <label htmlFor="message">Your message</label>
        <textarea
          id="message"
          rows={6}
          value={message}
          onChange={(event) => setMessage(event.target.value)}
          placeholder="Ask about general wellness or healthy routines..."
        />

        <button type="button" onClick={sendMessage} disabled={loading} className="primary-button">
          {loading ? 'Sending...' : 'Ask the coach'}
        </button>

        <div className="reply-box" style={{ marginTop: 16 }} aria-live="polite">
          <h2>Coach response</h2>
          <p>{reply || 'Your response will appear here.'}</p>
        </div>

        <section className="onboarding-card" style={{ marginTop: 16 }}>
          <h2>Connection</h2>
          <p>API: {API_BASE_URL}</p>
          <p role="status">Status: {apiStatus}</p>
          <button type="button" className="secondary-button" onClick={checkApi} disabled={apiStatus === 'checking'}>
            {apiStatus === 'checking' ? 'Checking...' : 'Check backend connection'}
          </button>
        </section>
      </div>
    </div>
  )
}

export default App
