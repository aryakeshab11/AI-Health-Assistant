import { useEffect, useMemo, useState } from 'react'
import {
  getClientTimezone,
  getCurrentTimeForUser,
  getGreetingForUser,
} from './timezone'
import { useLiveVoice } from './hooks/useLiveVoice'

const STORAGE_KEY = 'ai-health-assistant-profile'
const THEME_KEY = 'ai-health-assistant-theme'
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
const MOODS = [
  { value: 'energized', label: 'Energized', icon: '☀️' },
  { value: 'steady', label: 'Steady', icon: '🌿' },
  { value: 'low_energy', label: 'Low energy', icon: '☁️' },
  { value: 'stressed', label: 'A little stressed', icon: '🌊' },
]
const WELLNESS_CARDS = [
  { title: 'A little movement', text: 'A gentle walk or jog can be a simple way to add movement to your day.', image: '/images/walk-jog.svg', alt: 'Illustration of a person jogging on a green path' },
  { title: 'Play your way', text: 'Choose movement that feels enjoyable—stretching, dancing, or a favorite game.', image: '/images/play-move.svg', alt: 'Illustration of friends playing with a ball outdoors' },
  { title: 'Make room for connection', text: 'A shared meal or a check-in with someone you care about can support connection.', image: '/images/family-time.svg', alt: 'Illustration of family and friends sharing time together' },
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
  const [mood, setMood] = useState('')
  const [treatment, setTreatment] = useState('')
  const [location, setLocation] = useState('')
  const [insurance, setInsurance] = useState('')
  const [radius, setRadius] = useState('25')
  const [careSearch, setCareSearch] = useState(null)
  const [voiceLanguage, setVoiceLanguage] = useState('auto')

  const {
    status: voiceStatus,
    error: voiceError,
    transcript: voiceTranscript,
    assistantText: voiceAssistantText,
    isMuted: voiceIsMuted,
    startVoice: voiceStart,
    stopVoice: voiceStop,
    toggleMute: voiceToggleMute,
  } = useLiveVoice({
    apiBaseUrl: API_BASE_URL,
    getAuthHeaders: () => ({ Authorization: `Bearer ${accessToken.trim()}` }),
  })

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
      const dark = theme === 'dark' || (theme === 'system' && window.matchMedia('(prefers-color-scheme: dark)').matches)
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

  const goalList = useMemo(() => goals.split(',').map((goal) => goal.trim()).filter(Boolean), [goals])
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
        headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${accessToken.trim()}` },
        body: JSON.stringify({
          message: message.trim(),
          goals: goalList,
          context: { source: 'webapp', health_focus: healthFocus, timezone: userTimezone, optional_mood: mood || undefined },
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
      if (error.name === 'TimeoutError') setReply('The request timed out. Check that the backend and LLM service are responsive.')
      else if (error instanceof TypeError) setReply(`Could not connect to ${API_BASE_URL}. Confirm FastAPI is running, the API URL is correct, and CORS allows this frontend origin.`)
      else setReply(error.message || 'The request failed.')
    } finally {
      setLoading(false)
    }
  }

  const findCareOptions = (event) => {
    event.preventDefault()
    if (!treatment.trim() || !location.trim()) return
    const query = [treatment.trim(), location.trim(), 'healthcare provider'].join(' ')
    setCareSearch({
      query,
      mapsUrl: `https://google.com{encodeURIComponent(query)}`,
      insurerUrl: insurance.trim()
        ? `https://google.com/search?q=${encodeURIComponent(`${insurance.trim()} official provider directory ${treatment.trim()} ${location.trim()}`)}`
        : null,
    })
  }

  return (
    <main className="app-shell">
      <div className="dashboard">
        <header className="topbar">
          <a className="brand" href="#home" aria-label="AI Health Assistant home"><span className="brand-mark" aria-hidden="true">+</span><span>well<span className="brand-accent">path</span></span></a>
          <nav className="main-nav" aria-label="Main navigation"><a href="#wellness">Wellness</a><a href="#care-navigation">Find care</a><a href="#assistant">Ask Assistant</a></nav>
          <div className="theme-picker"><label htmlFor="theme-select">Theme</label><select id="theme-select" value={theme} onChange={(event) => setTheme(event.target.value)}>{THEME_OPTIONS.map((option) => <option key={option.value} value={option.value}>{option.label}</option>)}</select></div>
        </header>

        <section className="welcome-hero" id="home" aria-labelledby="welcome-title">
          <div className="hero-copy">
            <span className="eyebrow">A little support, at your pace</span>
            <h1 id="welcome-title">{greeting}. Your next step can be a small one.</h1>
            <p>Wellness ideas and practical help finding care—without the guesswork.</p>
            <div className="local-time">{currentLocalTime} · {userTimezone}</div>
          </div>
          <div className="hero-art" role="img" aria-label="Illustration of a person walking outdoors on a sunny day"><span className="sun-orb" /><span className="hill hill-back" /><span className="hill hill-front" /><span className="hero-person"><i /><b /></span></div>
        </section>

        <section className="mood-panel" aria-labelledby="mood-heading">
          <div><span className="eyebrow">Your check-in</span><h2 id="mood-heading">How are you feeling today?</h2><p>Optional—choose what fits, or skip. We won’t infer your mood.</p></div>
          <div className="mood-options" role="group" aria-label="Optional mood check-in">{MOODS.map((item) => <button key={item.value} type="button" className={`mood-choice ${mood === item.value ? 'selected' : ''}`} aria-pressed={mood === item.value} onClick={() => setMood(mood === item.value ? '' : item.value)}><span aria-hidden="true">{item.icon}</span>{item.label}</button>)}</div>
        </section>

        <section className="section-block" id="wellness" aria-labelledby="wellness-heading">
          <div className="section-heading"><div><span className="eyebrow">Ideas for today</span><h2 id="wellness-heading">Find a moment that feels good</h2></div><p>Pick what suits your energy. No streaks, pressure, or perfect routines required.</p></div>
          <section className="care-section" id="care-navigation" aria-labelledby="care-heading">
            <div className="care-intro"><span className="eyebrow">Care navigation</span><h2 id="care-heading">Looking for a treatment or provider?</h2><p>Search nearby options and check coverage directly with the provider and your insurer. We don’t have a verified provider directory connected yet, so results below are external search links—not confirmed availability or coverage.</p></div>
            <form className="care-form" onSubmit={findCareOptions}>
              <div className="form-grid">
                <div className="field field-wide"><label htmlFor="treatment">Treatment or type of care</label><input id="treatment" value={treatment} onChange={(event) => setTreatment(event.target.value)} placeholder="e.g., physical therapy, imaging" required maxLength={120} /></div>
                <div><label htmlFor="location">City, region, or postal code</label><input id="location" value={location} onChange={(event) => setLocation(event.target.value)} placeholder="e.g., Oakland, CA" required maxLength={120} autoComplete="address-level2" /></div>
                <div><label htmlFor="radius">Travel distance</label><select id="radius" value={radius} onChange={(event) => setRadius(event.target.value)}><option value="10">Within 10 miles</option><option value="25">Within 25 miles</option><option value="50">Within 50 miles</option><option value="100">Within 100 miles</option></select></div>
                <div className="field-wide"><label htmlFor="insurance">Insurance plan <span className="optional">(optional)</span></label><input id="insurance" value={insurance} onChange={(event) => setInsurance(event.target.value)} placeholder="Enter plan name to find its official directory" maxLength={120} /></div>
              </div>
              <button className="primary-button care-submit" type="submit">Search care options <span aria-hidden="true">→</span></button>
            </form>
            {careSearch && <div className="care-results" aria-live="polite"><h3>Search leads for “{treatment}” near {location}</h3><p className="match-reason"><strong>Why these links:</strong> They use the care type and location you entered. The map search uses your selected travel radius ({radius} miles) as a prompt only; confirm actual distance, services, and appointment availability with each provider.</p><div className="result-actions"><a className="result-link" href={careSearch.mapsUrl} target="_blank" rel="noreferrer">Search nearby providers <span aria-hidden="true">↗</span></a>{careSearch.insurerUrl ? <a className="result-link secondary-link" href={careSearch.insurerUrl} target="_blank" rel="noreferrer">Find {insurance}’s directory <span aria-hidden="true">↗</span></a> : <p>Add your insurance plan to search for its official provider directory.</p>}</div><div className="alternative-path"><strong>If care or coverage isn’t available</strong><p>Ask your insurer about in-network alternatives, out-of-network benefits, a network-gap exception, or a case manager. Ask the provider about financial assistance, payment plans, and referrals. Confirm details directly before booking.</p></div><p className="source-note">These search links are not endorsements. Verify the provider’s credentials, treatment availability, accepted plan, referral requirements, and costs directly. Avoid entering sensitive health details in public search engines.</p></div>}
          </section>

          <div className="content-grid">
            <section className="assistant-card" id="assistant" aria-labelledby="assistant-heading">
              <div className="section-heading"><div><span className="eyebrow">Your wellness space</span><h2 id="assistant-heading">Ask your assistant</h2></div></div>
              <section className="auth-card" aria-labelledby="access-heading">
                <h3 id="access-heading">API access</h3>
                <label htmlFor="api-token">Bearer token</label>
                <input id="api-token" type="password" autoComplete="off" value={accessToken} onChange={(event) => setAccessToken(event.target.value)} placeholder="Paste a valid API access token" />
                <button type="button" className="text-button" onClick={() => setAccessToken('')}>Clear token</button>
                <p className="tiny-text">Token remains in memory only and is cleared when you reload. This manual field is not a production sign-in flow.</p>
              </section>

              <div className="form-grid coach-inputs">
                <div><label htmlFor="health-focus">Guidance focus</label><select id="health-focus" value={healthFocus} onChange={(event) => setHealthFocus(event.target.value)}>{HEALTH_OPTIONS.map((option) => <option key={option.value} value={option.value}>{option.label}</option>)}</select></div>
                <div><label htmlFor="goals">Your goals</label><input id="goals" value={goals} onChange={(event) => setGoals(event.target.value)} placeholder="sleep, hydration, movement" /></div>
              </div>

              <label htmlFor="message">What would you like help with?</label>
              <textarea id="message" rows={5} value={message} onChange={(event) => setMessage(event.target.value)} placeholder="Ask about a wellness routine, preparing for an appointment, or questions to ask a provider…" />
              <button type="button" onClick={sendMessage} disabled={loading} className="primary-button">{loading ? 'Sending…' : 'Ask the assistant'}</button>

              <div className="reply-box" aria-live="polite">
                <h3>Assistant response</h3>
                <p>{reply || 'Your response will appear here.'}</p>
              </div>

              <div className="mt-3 flex flex-wrap items-center gap-3">
                <label className="text-sm">
                  <span className="mr-2">Spoken language</span>
                  <select
                    value={voiceLanguage}
                    onChange={(e) => setVoiceLanguage(e.target.value)}
                    className="rounded border px-2 py-1 text-sm"
                  >
                    <option value="auto">Auto-detect (For all language)</option>
                    <option value="Nepali" lang="ne">नेपाली (Nepali)</option>
                    <option value="Hindi" lang="hi">हिन्दी (Hindi)</option>
                    <option value="English">English</option>
                    <option value="Spanish" lang="es">Español</option>
                    <option value="Chinese" lang="zh">中文 (Chinese)</option>
                    <option value="Arabic" lang="ar">العربية</option>
                    <option value="French" lang="fr">Français</option>
                  </select>
                </label>

                {voiceStatus !== 'live' ? (
                  <button
                    type="button"
                    disabled={voiceStatus === 'connecting'}
                    onClick={() =>
                      startVoice({
                        language: voiceLanguage,
                        focus: guidanceFocus,
                        goals,
                        mood: selectedMood,
                      })
                    }
                    className="rounded bg-emerald-500 px-4 py-2 text-sm font-medium text-slate-950"
                  >
                    {voiceStatus === 'connecting' ? 'Connecting mic...' : 'Start live voice'}
                  </button>
                ) : (
                  <>
                    <button
                      type="button"
                      onClick={voiceToggleMute}
                      className="rounded border px-3 py-2 text-sm"
                    >
                      {voiceIsMuted ? 'Unmute mic' : 'Mute mic'}
                    </button>
                    <button
                      type="button"
                      onClick={voiceStop}
                      className="rounded bg-rose-500 px-4 py-2 text-sm font-medium text-white"
                    >
                      End live voice
                    </button>
                  </>
                )}
              </div>

              {(liveTranscript || liveAssistantText || voiceError) && (
                <div className="mt-4 space-y-2 rounded p-3 text-sm" aria-live="polite">
                  {voiceError && <p className="text-rose-400">{voiceError}</p>}
                  {voiceTranscript && (
                    <p>
                      <strong>You said:</strong> {voiceTranscript}
                    </p>
                  )}
                  {voiceAssistantText && (
                    <p>
                      <strong>Assistant:</strong> {voiceAssistantText}
                    </p>
                  )}
                </div>
              )}
            </section>

            <aside className="connection-card">
              <span className="eyebrow">Connection</span>
              <h2>App status</h2>
              <p>API: <span className="api-url">{API_BASE_URL}</span></p>
              <p role="status">Status: <strong>{apiStatus}</strong></p>
              <button
                type="button"
                className="secondary-button"
                onClick={checkApi}
                disabled={apiStatus === 'checking'}
              >
                {apiStatus === 'checking' ? 'Checking…' : 'Check backend connection'}
              </button>
              <div className="care-note">
                <span aria-hidden="true">✦</span>
                <p>Information here supports your choices—it does not replace professional medical advice.</p>
              </div>
            </aside>
          </div>

          <footer className="site-footer">
            <span>wellpath · Small steps, supported</span>
            <span>Care details can change—please verify directly.</span>
          </footer>
        </section>
      </div>
    </main>
  )
}

export default App

